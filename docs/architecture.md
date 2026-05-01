# Architecture

## Purpose

SentinelForge is structured as a modular Blue Team lab for developing, documenting, translating, and eventually validating detections.

The architecture favors small, reviewable components over a single large platform. This keeps the project realistic for portfolio review and easier to extend over time.

## High-Level Components

```text
Detection content
  -> Sigma source rules
  -> SIEM-specific translations
  -> Detection documentation

Lab environment
  -> Minimal Docker foundation check
  -> Wazuh planning
  -> Grafana planning
  -> Synthetic sample logs

Automation
  -> Detection file coverage validation
  -> Detection index generation
  -> Translation engine design scaffold
  -> Future rule parsing and conversion support

GitHub project hygiene
  -> Issue templates
  -> Pull request template
  -> Basic validation workflow
```

## Repository Layout

```text
.github/
  ISSUE_TEMPLATE/
  workflows/

docs/
  architecture.md
  roadmap.md
  detection-methodology.md
  cv-impact.md
  detections/
  case-studies/

detections/
  sigma/
  splunk/
  sentinel-kql/
  elastic/

lab/
  docker-compose.yml
  README.md
  wazuh/
  grafana/
  sample-logs/

scripts/
  validate_rules.py
  generate_detection_index.py
  translation_engine_design.py
  generate_detection_docs.py
  convert_sigma.py
```

## Detection Flow

1. Define the detection objective.
2. Identify required telemetry and fields.
3. Write the Sigma rule first when possible.
4. Document MITRE ATT&CK mapping, false positives, limitations, and tuning notes.
5. Add SIEM-specific translations only when the logic is understood.
6. Validate against sample or lab telemetry before marking complete.

## Current Implementation State

The repository currently contains structure, documentation, the first five draft detections across Sigma, Splunk SPL, Microsoft Sentinel KQL, Markdown writeups, synthetic sample logs, simple Python utilities for file coverage validation and index generation, a Translation Engine MVP design scaffold, GitHub project templates, a basic validation workflow, a Windows brute force case study, and a minimal Docker lab foundation check. The detections are not yet lab-validated. Wazuh, Grafana, live telemetry capture, conversion automation, and deeper query validation are not implemented yet.

## Design Principles

- Keep detections readable and auditable.
- Avoid unsupported assumptions about telemetry.
- Separate detection logic from lab infrastructure.
- Document limitations and false positives with every detection.
- Prefer small detection packs that can be reviewed independently.

## Limitations

- The lab currently provides only a Docker foundation check.
- No data pipeline is currently configured.
- No SIEM backend is connected.
- Wazuh and Grafana are not deployed.
