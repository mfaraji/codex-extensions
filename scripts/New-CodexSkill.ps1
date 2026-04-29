param(
  [Parameter(Mandatory = $true)]
  [string]$Name,

  [string]$Description = "Describe what this skill does and when to use it.",

  [string]$DisplayName,

  [string]$ShortDescription,

  [string]$DefaultPrompt,

  [string]$Destination = "skills"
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

$repoRoot = Get-RepoRoot
$skillName = Normalize-Name $Name

if ([string]::IsNullOrWhiteSpace($skillName)) {
  throw "Skill name must include at least one letter or digit."
}

$skillTitle = To-TitleCase $skillName
$resolvedDisplayName = if ($DisplayName) { $DisplayName } else { $skillTitle }
$resolvedShortDescription = if ($ShortDescription) { $ShortDescription } else { "Help with $resolvedDisplayName workflows" }
$resolvedDefaultPrompt = if ($DefaultPrompt) { $DefaultPrompt } else { "Use $" + $skillName + " to help with this task." }

$targetRoot = Join-Path $repoRoot $Destination
$targetDir = Join-Path $targetRoot $skillName

if (Test-Path $targetDir) {
  throw "Skill already exists at $targetDir"
}

$replacements = @{
  "__SKILL_NAME__" = $skillName
  "__SKILL_TITLE__" = $skillTitle
  "__SKILL_DESCRIPTION__" = $Description
  "__SKILL_DISPLAY_NAME__" = $resolvedDisplayName
  "__SKILL_SHORT_DESCRIPTION__" = $resolvedShortDescription
  "__SKILL_DEFAULT_PROMPT__" = $resolvedDefaultPrompt
}

$templateRoot = Join-Path $repoRoot "templates\\skill"

Write-TemplatedFile `
  -SourcePath (Join-Path $templateRoot "SKILL.md") `
  -DestinationPath (Join-Path $targetDir "SKILL.md") `
  -Replacements $replacements

Write-TemplatedFile `
  -SourcePath (Join-Path $templateRoot "agents\\openai.yaml") `
  -DestinationPath (Join-Path $targetDir "agents\\openai.yaml") `
  -Replacements $replacements

Write-Host "Created skill: $targetDir"

