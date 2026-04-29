param(
  [Parameter(Mandatory = $true)]
  [string]$Name,

  [string]$Description = "Brief plugin description.",

  [string]$DisplayName,

  [string]$ShortDescription,

  [string]$Category = "Productivity",

  [switch]$IncludeSkill,

  [switch]$AddToMarketplace,

  [string]$Destination = "plugins"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Normalize-Name {
  param([string]$Value)

  $normalized = $Value.Trim().ToLowerInvariant()
  $normalized = [regex]::Replace($normalized, "[^a-z0-9]+", "-")
  $normalized = [regex]::Replace($normalized, "-{2,}", "-")
  return $normalized.Trim("-")
}

function To-TitleCase {
  param([string]$Value)

  $textInfo = [System.Globalization.CultureInfo]::InvariantCulture.TextInfo
  $parts = $Value.Split("-", [System.StringSplitOptions]::RemoveEmptyEntries)
  return ($parts | ForEach-Object { $textInfo.ToTitleCase($_) }) -join " "
}

function Get-RepoRoot {
  return (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
}

function Write-TemplatedFile {
  param(
    [string]$SourcePath,
    [string]$DestinationPath,
    [hashtable]$Replacements
  )

  $content = Get-Content -Raw $SourcePath
  foreach ($key in $Replacements.Keys) {
    $content = $content.Replace($key, $Replacements[$key])
  }

  $parent = Split-Path -Parent $DestinationPath
  if (-not (Test-Path $parent)) {
    New-Item -ItemType Directory -Path $parent | Out-Null
  }

  Set-Content -Path $DestinationPath -Value $content
}

function Add-PluginToMarketplace {
  param(
    [string]$MarketplacePath,
    [string]$PluginName,
    [string]$PluginCategory
  )

  $json = Get-Content -Raw $MarketplacePath | ConvertFrom-Json
  $existing = @($json.plugins | Where-Object { $_.name -eq $PluginName })
  if ($existing.Count -gt 0) {
    throw "Marketplace already contains a plugin entry for '$PluginName'."
  }

  $entry = [pscustomobject]@{
    name = $PluginName
    source = [pscustomobject]@{
      source = "local"
      path = "./plugins/$PluginName"
    }
    policy = [pscustomobject]@{
      installation = "AVAILABLE"
      authentication = "ON_INSTALL"
    }
    category = $PluginCategory
  }

  $json.plugins += $entry
  $json | ConvertTo-Json -Depth 10 | Set-Content -Path $MarketplacePath
}

$repoRoot = Get-RepoRoot
$pluginName = Normalize-Name $Name

if ([string]::IsNullOrWhiteSpace($pluginName)) {
  throw "Plugin name must include at least one letter or digit."
}

$pluginTitle = To-TitleCase $pluginName
$resolvedDisplayName = if ($DisplayName) { $DisplayName } else { $pluginTitle }
$resolvedShortDescription = if ($ShortDescription) { $ShortDescription } else { "Plugin for $resolvedDisplayName workflows" }

$targetRoot = Join-Path $repoRoot $Destination
$targetDir = Join-Path $targetRoot $pluginName

if (Test-Path $targetDir) {
  throw "Plugin already exists at $targetDir"
}

$templateRoot = Join-Path $repoRoot "templates\\plugin"
$pluginReplacements = @{
  "__PLUGIN_NAME__" = $pluginName
  "__PLUGIN_DESCRIPTION__" = $Description
  "__PLUGIN_DISPLAY_NAME__" = $resolvedDisplayName
  "__PLUGIN_SHORT_DESCRIPTION__" = $resolvedShortDescription
  "__PLUGIN_CATEGORY__" = $Category
}

Write-TemplatedFile `
  -SourcePath (Join-Path $templateRoot ".codex-plugin\\plugin.json") `
  -DestinationPath (Join-Path $targetDir ".codex-plugin\\plugin.json") `
  -Replacements $pluginReplacements

Write-TemplatedFile `
  -SourcePath (Join-Path $templateRoot "skills\\README.md") `
  -DestinationPath (Join-Path $targetDir "skills\\README.md") `
  -Replacements $pluginReplacements

$assetsDir = Join-Path $targetDir "assets"
if (-not (Test-Path $assetsDir)) {
  New-Item -ItemType Directory -Path $assetsDir | Out-Null
}
Set-Content -Path (Join-Path $assetsDir ".gitkeep") -Value ""

if ($IncludeSkill) {
  $skillTemplateRoot = Join-Path $repoRoot "templates\\skill"
  $bundledSkillName = $pluginName
  $bundledSkillReplacements = @{
    "__SKILL_NAME__" = $bundledSkillName
    "__SKILL_TITLE__" = $pluginTitle
    "__SKILL_DESCRIPTION__" = "Describe what this bundled skill does and when to use it."
    "__SKILL_DISPLAY_NAME__" = $resolvedDisplayName
    "__SKILL_SHORT_DESCRIPTION__" = "Help with $resolvedDisplayName workflows"
    "__SKILL_DEFAULT_PROMPT__" = "Use $" + $bundledSkillName + " to help with this plugin's tasks."
  }

  Write-TemplatedFile `
    -SourcePath (Join-Path $skillTemplateRoot "SKILL.md") `
    -DestinationPath (Join-Path $targetDir "skills\\$bundledSkillName\\SKILL.md") `
    -Replacements $bundledSkillReplacements

  Write-TemplatedFile `
    -SourcePath (Join-Path $skillTemplateRoot "agents\\openai.yaml") `
    -DestinationPath (Join-Path $targetDir "skills\\$bundledSkillName\\agents\\openai.yaml") `
    -Replacements $bundledSkillReplacements
}

if ($AddToMarketplace) {
  Add-PluginToMarketplace `
    -MarketplacePath (Join-Path $repoRoot ".agents\\plugins\\marketplace.json") `
    -PluginName $pluginName `
    -PluginCategory $Category
}

Write-Host "Created plugin: $targetDir"

