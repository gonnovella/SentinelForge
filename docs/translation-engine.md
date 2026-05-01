# Translation Engine MVP

## Purpose

The SentinelForge Translation Engine is a planned MVP for turning Sigma-first detections into reviewable SIEM-specific outputs.

The goal is not fully automatic, blind conversion. The goal is a transparent workflow that helps a detection engineer understand field mappings, backend limitations, and where manual review is required.

## Positioning

SentinelForge should present Sigma as the source detection format and treat Splunk SPL, Microsoft Sentinel KQL, and Elastic as target backends.

The Translation Engine should support portfolio credibility by showing:

- Sigma-first detection design.
- Cross-platform detection awareness.
- Field compatibility checks.
- Backend-specific limitations.
- Human-reviewable output.

## Supported Formats

### Source

- Sigma YAML.

### MVP Targets

- Splunk SPL.
- Microsoft Sentinel KQL.
- Elastic-compatible query structure.

Elastic support should start as a documented target design. It should not be marked implemented until real Elastic output exists and is reviewed.

## MVP Architecture

```text
Sigma rule
  -> Parse rule metadata
  -> Extract logsource
  -> Extract detection selections
  -> Normalize field references
  -> Apply backend field mapping
  -> Generate target query draft
  -> Emit warnings and review notes
  -> Write output only after human review
```

## Core Components

### Sigma Loader

Responsibilities:

- Read Sigma YAML.
- Extract title, id, status, description, logsource, detection, fields, false positives, level, and tags.
- Reject unsupported or malformed rules clearly.

MVP note:

- The repository currently does not include a YAML dependency.
- The first implementation must choose either a documented dependency or a limited parser strategy.

### Intermediate Detection Model

Responsibilities:

- Represent rule metadata.
- Represent logsource.
- Represent field conditions.
- Represent operators such as contains, endswith, equality, and simple lists.
- Preserve unsupported constructs as warnings.

MVP constraints:

- Keep the model small.
- Do not support every Sigma feature at first.
- Reject or warn on correlation rules until correlation translation is designed.

### Field Mapping Layer

Responsibilities:

- Map Sigma fields to backend-specific fields.
- Track when a field is ambiguous or unavailable.
- Emit compatibility warnings.

Example field mappings:

| Sigma Field | Splunk Candidate | Sentinel KQL Candidate | Elastic Candidate |
| --- | --- | --- | --- |
| `EventID` | `EventCode` | `EventID` | `event.code` |
| `Image` | `Image` or `NewProcessName` | `EventData.Image` or `EventData.NewProcessName` | `process.executable` |
| `CommandLine` | `CommandLine` | `EventData.CommandLine` | `process.command_line` |
| `ParentImage` | `ParentImage` | `EventData.ParentImage` | `process.parent.executable` |
| `TargetUserName` | `TargetUserName` | `EventData.TargetUserName` | `user.name` |
| `IpAddress` | `IpAddress` | `EventData.IpAddress` | `source.ip` |
| `TaskContent` | `TaskContent` | `EventData.TaskContent` | backend-specific/custom |

Field mapping must be configurable because real ingestion pipelines vary.

### Backend Generators

#### Splunk SPL Generator

Responsibilities:

- Generate a readable SPL draft.
- Map Windows Security source assumptions.
- Translate equality, contains, endswith, and simple OR lists.
- Include comments or warnings outside the query output when manual review is needed.

Constraints:

- Splunk field extraction varies by sourcetype and TA configuration.
- Correlation logic requires `stats`, `streamstats`, or `transaction` decisions and should not be auto-generated casually.

#### Sentinel KQL Generator

Responsibilities:

- Generate a readable KQL draft.
- Prefer `WindowsEvent` and `EventData` fields for the current repository.
- Translate equality, contains, endswith, and simple OR lists.
- Emit warnings when `SecurityEvent` or custom table mapping may be required.

Constraints:

- Sentinel field structure differs by connector.
- `EventData` access may need adjustment depending on ingestion.
- Correlation logic requires explicit time-window design.

#### Elastic Generator

Responsibilities:

- Generate an Elastic-compatible draft structure.
- Prefer ECS-style fields when appropriate.
- Identify fields that are not cleanly available in ECS.

Constraints:

- Windows event ingestion into Elastic can vary.
- Some current fields, such as `TaskContent`, may require custom mappings.
- Elastic support should remain experimental until tested.

## Mapping Logic

MVP translation should support:

- Equality checks.
- `contains`.
- `endswith`.
- Lists treated as OR conditions.
- Simple `and`, `or`, and `not` conditions.
- Basic field output lists.

MVP translation should warn or stop on:

- Sigma correlation rules.
- Complex nested conditions.
- Backend-specific unsupported operators.
- Ambiguous field names.
- Missing field mappings.
- Unknown logsource mappings.

## Field Compatibility Constraints

Field compatibility is the main technical risk.

Key constraints:

- Sigma field names are not guaranteed to match Splunk, Sentinel, or Elastic field names.
- Windows Security logs and Sysmon logs expose different process fields.
- Sentinel may use `WindowsEvent`, `SecurityEvent`, or custom tables.
- Splunk field names depend on parsing and Technology Add-ons.
- Elastic ECS may not represent every Windows event field directly.
- Case sensitivity differs by backend and operator.
- Correlation rules require backend-specific aggregation logic.

The engine should produce warnings before producing misleading output.

## MVP Workflow

1. Select one simple Sigma rule.
2. Parse metadata and simple detection logic.
3. Apply backend field mappings.
4. Generate SPL, KQL, and Elastic draft outputs.
5. Emit warnings for assumptions.
6. Compare generated output with the manually reviewed detection files.
7. Document differences.
8. Only then consider writing generated output to detection folders.

Recommended first candidate:

- `detections/sigma/powershell_encoded_command.yml`

Reason:

- Simple process creation logic.
- No correlation.
- Clear fields: `Image`, `CommandLine`, `ParentImage`, `User`.

## Output Policy

The first implementation should not overwrite existing reviewed detections.

Recommended output location:

```text
lab/translation-output/
```

Generated files should include:

- Target query draft.
- Field mapping report.
- Warnings.
- Unsupported Sigma features.

## Review Requirements

Before accepting generated output:

- Confirm the target query parses.
- Confirm field names match the target backend.
- Confirm detection intent is preserved.
- Confirm limitations are documented.
- Compare output against manually reviewed rules.

## Future Automation Roadmap

### Phase 1: Design Scaffold

- Document architecture.
- Add a script scaffold.
- Define target backends.
- Define field mapping constraints.

### Phase 2: Simple Rule Introspection

- Parse basic Sigma metadata.
- List fields used by each rule.
- Identify unsupported constructs.
- Produce a compatibility report without generating queries.

### Phase 3: Draft Query Generation

- Generate SPL/KQL/Elastic drafts for simple non-correlation rules.
- Output warnings.
- Write to a review folder only.

### Phase 4: Comparison Against Reviewed Rules

- Compare generated drafts to existing reviewed SPL/KQL.
- Document differences.
- Improve mappings.

### Phase 5: Controlled Backend Testing

- Run generated queries in target tools.
- Capture parser errors.
- Update mapping rules.

### Phase 6: Optional Assisted Conversion

- Allow controlled output to detection folders only after review.
- Require validation status and manual approval.

## Non-Goals

- Fully automatic production conversion.
- Silent overwrites of reviewed queries.
- Complete Sigma feature coverage in MVP.
- Backend-specific optimization before correctness.
- Claiming Elastic support before real output exists.

## Credibility Notes

The Translation Engine should improve SentinelForge as a portfolio by showing cross-platform detection engineering thinking.

It will hurt credibility if it produces untested queries and presents them as validated. Keep generated output clearly labeled as draft until backend testing exists.
