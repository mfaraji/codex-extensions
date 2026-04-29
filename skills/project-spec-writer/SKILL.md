---
name: project-spec-writer
description: Generate a professional Markdown project specification from project briefs, business requirements, meeting notes, workshop notes, decision logs, emails, chat summaries, architecture notes, user stories, spreadsheets, tables, and related project materials. Use when Codex needs to consolidate messy or partial project source material into a traceable spec.md, separate facts from assumptions, identify open questions and risks, prepare a business and technical specification for alignment, or organize project source documents into a spec-friendly folder structure before drafting.
---

# Project Spec Writer

## Core Approach

If `project-docs/structure.md` exists, read it before traversing project folders or generating `spec.md`. Use it as the primary guide to understand where project materials live, which folders should be included or excluded, and how future spec updates should interpret the workspace.

Read all provided source material before drafting. Extract the real requirements, consolidate repeated points, and normalize messy notes into clear professional language.

Prefer explicit source statements over inference. Do not invent requirements. If a point is implied but not confirmed, place it under `Assumptions` or `Open Questions`.

Treat meeting notes as potentially incomplete unless corroborated. If sources conflict, call out the conflict instead of choosing a side.

Produce `spec.md` in Markdown. Return only the contents of the file unless the user asks to create or edit a local file directly.

## Workspace Organization

When the user asks to organize project materials before generating the spec, create a predictable source-material folder structure and move relevant documents into it. Do this only when the user explicitly asks for organization, cleanup, or moving files.

Use a flexible structure that fits the actual project materials. Start from this recommended structure, but add, rename, merge, or omit folders when the document set clearly calls for a different organization:

```text
project-docs/
  00-inbox/
  01-briefs-and-charters/
  02-meeting-notes/
  03-requirements/
  04-decisions/
  05-architecture-and-technical/
  06-data-and-reporting/
  07-user-research-and-stakeholders/
  08-planning-and-timeline/
  09-reference-materials/
  structure.md
  manifest.md
spec.md
```

Use these folder meanings as a starting point:

- `00-inbox/`: relevant files that do not clearly fit a category yet.
- `01-briefs-and-charters/`: project briefs, charters, business cases, mandates, strategy notes.
- `02-meeting-notes/`: meeting notes, workshop notes, transcripts, agenda files, readouts.
- `03-requirements/`: business requirements, user stories, acceptance criteria, feature lists.
- `04-decisions/`: decision logs, approval notes, governance decisions, option analyses.
- `05-architecture-and-technical/`: architecture notes, system diagrams, integration notes, platform constraints.
- `06-data-and-reporting/`: data dictionaries, spreadsheets, data models, reporting notes, source system notes.
- `07-user-research-and-stakeholders/`: personas, stakeholder maps, research notes, interview summaries.
- `08-planning-and-timeline/`: roadmaps, milestones, delivery plans, RAID logs, project schedules.
- `09-reference-materials/`: policy, standards, external references, background documents.

Create additional folders when useful, such as `procurement-and-vendors/`, `security-and-privacy/`, `operations-and-support/`, `communications/`, `testing-and-validation/`, or project-specific domains. Prefer clear folder names over forcing unusual documents into weak categories.

Before moving files, inventory candidate documents and ignore implementation files unless they clarify requirements or architecture. Common relevant extensions include `.md`, `.txt`, `.docx`, `.pdf`, `.pptx`, `.xlsx`, `.csv`, `.tsv`, `.yaml`, `.yml`, and `.json`. Avoid moving source code, dependency folders, build outputs, environment files, or hidden tool directories unless the user specifically requests it.

Preserve the original file names where possible. If a destination file already exists, add a short numeric suffix rather than overwriting. If the workspace is a git repository and files are tracked, prefer `git mv` for moves.

Create or update `project-docs/structure.md` after deciding the organization. Explain:

- The purpose of `project-docs/`.
- Each folder that exists and what belongs there.
- Any project-specific folders and why they were created.
- What should remain outside `project-docs/`.
- How future Codex runs should use the structure when updating `spec.md`.

On future runs, read `project-docs/structure.md` first, then use `project-docs/manifest.md` and the documented folder meanings to decide which files to review for `spec.md`. If the actual folder contents conflict with `structure.md`, note the mismatch in `manifest.md` or in the spec source summary rather than silently guessing.

Create or update `project-docs/manifest.md` after organizing. Include:

- Date organized.
- Original path.
- New path.
- Document category.
- Short reason for placement.
- Notes about unclear, duplicate, conflicting, or unreadable files.

Use `project-docs/manifest.md` as a source map when generating `spec.md`. In `Appendix: Source Summary`, refer to organized document paths so future runs can quickly find the source basis.

## Incremental Spec Updates

When the user asks to update an existing `spec.md`, avoid scanning everything by default. Read `project-docs/structure.md` first when it exists, then use a change list to identify only the files that need review.

Accept change lists from:

- User-provided added, modified, moved, or deleted file paths.
- Git status, git diff, or another version-control change list when available.
- `project-docs/manifest.md` entries when the user points to recent organization changes.

Use this workflow:

1. Read `project-docs/structure.md` to understand the document map.
2. Read the current `spec.md`.
3. Read `project-docs/manifest.md` when it exists.
4. Identify changed source files and classify them as added, modified, moved, deleted, or unclear.
5. Review only changed relevant source files, plus any directly related source files needed to resolve context or conflicts.
6. Update only affected sections of `spec.md`, preserving stable content that is not impacted by the changed files.
7. Update `Appendix: Source Summary` so it reflects added, modified, moved, or removed sources.
8. Record important uncertainty under `Open Questions`, `Risks and Issues`, or `Assumptions` instead of silently removing context.

For deleted source files, do not automatically delete related spec content. First determine whether the removed file was the only source for that content. If it was, either remove the content or mark it as no longer source-backed, depending on the user's intent and the remaining evidence.

For moved files, update source references and `manifest.md` paths without treating the move as a content change unless the file contents also changed.

If no change list is provided and the workspace is a git repository, inspect version-control status to infer changed files. If no reliable change list is available, say that an incremental update is not safe and ask for a changed-file list or permission to do a broader scan.

## Source Handling

Use these rules while interpreting inputs:

- Keep confirmed facts, assumptions, open questions, and risks distinct.
- Consolidate duplicates into one clear statement.
- Preserve useful source traceability with short notes such as `Source basis: meeting notes dated April 12 and project brief v2`.
- Mark tentative dates, phases, dependencies, and decisions as tentative when the source material does not confirm them.
- Include sections even when details are missing; write `Not clearly defined in the source materials.` rather than leaving blanks.
- Capture source reliability caveats when source material is incomplete, outdated, informal, or contradicted elsewhere.

## Required Output Structure

Use this structure for `spec.md` unless the user provides a different template:

```markdown
# Project Specification

## 1. Overview
- Project name
- Short summary of the project
- Business context
- Problem statement
- Objectives

## 2. Scope
### In Scope
- Included capabilities, deliverables, or work areas

### Out of Scope
- Explicitly excluded or currently deferred items

## 3. Stakeholders
- Key stakeholders, teams, user groups, and owners mentioned in the materials

## 4. Users and Use Cases
- Primary user types
- Key use cases or jobs to be done
- Important workflows described in the materials

## 5. Functional Requirements
- Numbered requirements
- Group related requirements by theme when useful

## 6. Non-Functional Requirements
- Performance
- Security
- Privacy
- Accessibility
- Compliance
- Availability
- Maintainability
- Scalability
- Auditability

## 7. Data Requirements
- Required data sources
- Key entities or data domains
- Data inputs and outputs
- Data quality expectations
- Data dependencies
- Known data gaps or readiness issues

## 8. Technical Considerations
- Architecture constraints
- System dependencies
- Integration points
- Platform or tooling considerations
- Known technical assumptions or limitations

## 9. Decisions Already Made
- Confirmed decisions
- Rationale when available
- Source basis when possible

## 10. Open Questions
- Actionable unresolved questions that need clarification

## 11. Risks and Issues
- Delivery risks
- Technical risks
- Data risks
- Governance or operational risks
- Known blockers or concerns

## 12. Assumptions
- Assumptions necessary to interpret the current material

## 13. Milestones or Timeline
- Dates, phases, or delivery sequencing mentioned
- Mark tentative dates as tentative

## 14. Appendix: Source Summary
- Source name
- Source type
- Brief relevance
- Reliability caveats, if any
```

## Requirement Writing

Write functional requirements as precise, testable statements. Prefer:

- `The system must...` for confirmed mandatory behavior.
- `The solution should...` for expected but potentially negotiable behavior.
- `The team will need to...` for delivery, discovery, governance, or operational work.

Do not convert vague notes into false certainty. If a note says stakeholders discussed an idea, capture it as a proposed capability, open question, or assumption unless the source confirms a decision.

## Conflict Handling

When sources disagree, include a clear note:

```markdown
Conflict identified: [short explanation of the disagreement and the sources involved].
```

Place the conflict in the most relevant section and, if needed, repeat it under `Open Questions` as a clarification item.

## Quality Bar

Make the final `spec.md` concise, structured, and circulation-ready. It should be useful to product managers, delivery leads, business owners, solution architects, developers, data teams, and governance stakeholders.

Prioritize clarity, traceability, and decision usefulness over exhaustive transcription.
