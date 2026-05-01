# Scripts

## Purpose

This folder contains small Python utilities that support detection engineering workflows in SentinelForge.

Scripts use only the Python standard library unless documented otherwise.

## Available Scripts

### validate_rules.py

Checks that every detection has matching files in:

- `detections/sigma/`
- `detections/splunk/`
- `detections/sentinel-kql/`
- `docs/detections/`

Run from the repository root:

```powershell
python scripts/validate_rules.py
```

The script prints missing files clearly and exits with a non-zero status if validation fails.

### generate_detection_index.py

Generates or updates `docs/detection-index.md` with:

- Detection name
- Sigma, Splunk SPL, and Sentinel KQL coverage
- MITRE ATT&CK technique
- Documentation link

Run from the repository root:

```powershell
python scripts/generate_detection_index.py
```

Run validation after generating the index:

```powershell
python scripts/validate_rules.py
```

### translation_engine_design.py

Prints the planned Translation Engine MVP architecture.

Run from the repository root:

```powershell
python scripts/translation_engine_design.py
```

This script is design-only and does not convert Sigma rules yet.

## Planned Scripts

### generate_detection_docs.py

Reserved for future generated documentation support.

Current behavior:

- Prints a clear "not implemented yet" message.
- Exits with a non-zero status.

Planned purpose:

- Generate consistent detection documentation from rule metadata.
- Reduce manual formatting drift across detection writeups.
- Support portfolio-ready output once detections exist.

### convert_sigma.py

Reserved for future Sigma-to-SIEM conversion support.

Current behavior:

- Prints a clear "not implemented yet" message.
- Exits with a non-zero status.

Planned purpose:

- Assist with Sigma-to-SIEM translation workflows.
- Keep conversions reviewable rather than fully automatic.
- Support future Splunk SPL, Microsoft Sentinel KQL, and Elastic-compatible outputs.

## Current Status

- `validate_rules.py` is implemented.
- `generate_detection_index.py` is implemented.
- `generate_detection_docs.py` is a non-empty planned stub and is not implemented yet.
- `convert_sigma.py` is a non-empty planned stub and is not implemented yet.

## Development Guidelines

- Keep scripts small and readable.
- Prefer explicit validation errors over silent behavior.
- Do not invent detection fields or telemetry mappings.
- Add usage examples only after the command works.
- Keep generated output reviewable by a human analyst.

## Limitations

- `validate_rules.py` checks file coverage only; it does not parse Sigma, SPL, KQL, or Markdown content.
- `generate_detection_index.py` reads MITRE mapping from Markdown detection docs.
- Query validation still requires SIEM-specific tooling or controlled lab telemetry.
