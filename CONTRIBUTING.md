# Contributing

Thank you for considering a contribution to SentinelForge.

SentinelForge is a defensive Blue Team detection engineering lab. Contributions should improve detection quality, documentation clarity, validation, or safe local lab workflows.

## Defensive Use Only

This project is for educational and defensive security use. Do not contribute content that enables unauthorized access, evasion, exploitation, credential theft, or real-world abuse.

Acceptable contributions include:

- Detection rules and queries.
- Detection documentation.
- Validation scripts.
- Synthetic or sanitized sample logs.
- Lab documentation.
- Defensive analysis and tuning guidance.

Do not submit:

- Real credentials, tokens, customer data, or internal hostnames.
- Real company domains or private IP inventories.
- Malware, exploit code, or offensive playbooks.
- Claims that detections are validated without evidence.

## Detection Contribution Requirements

Each detection must include matching files where applicable:

- `detections/sigma/<detection_name>.yml`
- `detections/splunk/<detection_name>.spl`
- `detections/sentinel-kql/<detection_name>.kql`
- `docs/detections/<detection_name>.md`

Detection documentation must include:

- Title
- Objective
- Required telemetry
- Detection logic
- Query or rule
- MITRE ATT&CK mapping
- False positives
- Tuning notes
- Test procedure
- Expected result
- Limitations

## Quality Standards

- Keep changes small and reviewable.
- Make telemetry assumptions explicit.
- Do not invent fields to make detections work.
- Prefer high-signal logic over broad generic matching.
- Include limitations and false positives.
- Use synthetic or sanitized sample data only.
- Avoid claiming production readiness.

## Validation Commands

Run the current validation checks before submitting changes:

```powershell
python scripts/validate_rules.py
python scripts/generate_detection_index.py
```

Validate sample JSON files when editing `lab/sample-logs/`:

```powershell
python -m json.tool lab/sample-logs/windows_bruteforce_sample.json
python -m json.tool lab/sample-logs/powershell_encoded_command_sample.json
python -m json.tool lab/sample-logs/local_admin_creation_sample.json
python -m json.tool lab/sample-logs/scheduled_task_creation_sample.json
```

## Documentation Style

- Use clear professional English.
- Keep claims tied to committed files and evidence.
- State whether data is synthetic, lab-captured, or live-tested.
- Avoid hype and marketing language.

## Pull Request Checklist

- Detection coverage validation passes.
- Documentation links work.
- New detections include all required sections.
- MITRE ATT&CK mappings are justified.
- False positives and limitations are documented.
- Sample data is synthetic or sanitized.
- No production-readiness claims were added.
