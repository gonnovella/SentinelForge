# GitHub Issues Plan

## Purpose

This file provides small, actionable issue ideas for managing SentinelForge on GitHub.

Issues should be copied into GitHub as needed and adjusted if the repository state changes.

## MVP Issues

### Add Markdown section validation to validate_rules.py

Labels: `automation`, `validation`, `good first issue`

Goal:

- Extend `scripts/validate_rules.py` to verify required sections exist in every detection writeup.

Acceptance criteria:

- The script checks all Markdown files under `docs/detections/` except `README.md`.
- Missing sections are printed clearly.
- The script exits non-zero when required sections are missing.

### Add basic Sigma YAML syntax validation

Labels: `automation`, `sigma`, `validation`

Goal:

- Add a simple validation path for Sigma YAML parsing.

Acceptance criteria:

- The validation approach is documented.
- Missing parser dependencies are handled with a clear message.
- No network dependency is required during validation.

### Add Markdown link checking to CI

Labels: `automation`, `documentation`, `validation`, `good first issue`

Goal:

- Add a simple repository link check that can run in CI.

Acceptance criteria:

- The check uses only standard tooling or a small standard-library script.
- Broken local Markdown links are printed clearly.
- The check runs in the GitHub Actions validation workflow.

### Document sample log field assumptions

Labels: `documentation`, `sample-logs`, `validation`

Goal:

- Make the synthetic sample log schema easier to review.

Acceptance criteria:

- `lab/sample-logs/README.md` lists shared fields used by the sample logs.
- The document explains flattened fields and `EventData`.
- The document states that sample logs are synthetic.

## Detection Expansion Issues

### Add detection template

Labels: `documentation`, `detection-engineering`

Goal:

- Create a reusable Markdown template for future detections.

Acceptance criteria:

- Template includes every required detection section.
- Template includes placeholders for Sigma, SPL, and KQL links.
- Template includes limitations and false positives.

### Add Windows password spraying detection

Labels: `detection`, `sigma`, `splunk`, `sentinel-kql`, `mitre`

Goal:

- Add a high-signal password spraying detection.

Acceptance criteria:

- Sigma, Splunk SPL, Sentinel KQL, and Markdown documentation are added.
- Required telemetry and field assumptions are explicit.
- MITRE ATT&CK mapping, false positives, tuning notes, test procedure, expected result, and limitations are documented.

### Add suspicious service creation detection

Labels: `detection`, `sigma`, `splunk`, `sentinel-kql`, `mitre`

Goal:

- Detect suspicious Windows service creation behavior.

Acceptance criteria:

- Detection uses realistic Windows telemetry assumptions.
- Query logic avoids broad generic matching where possible.
- All required detection documentation sections are present.

## Lab Validation Issues

### Add sample-log validation script

Labels: `automation`, `sample-logs`, `validation`

Goal:

- Add a script that checks synthetic sample logs contain fields required by supported detections.

Acceptance criteria:

- Script uses only Python standard library.
- Script validates JSON parsing.
- Missing fields are printed clearly.

### Capture first controlled lab event sample

Labels: `lab`, `sample-logs`, `validation`

Goal:

- Add one lab-captured event sample for a detection after controlled testing.

Acceptance criteria:

- The event source and collection method are documented.
- The sample does not contain real personal or company data.
- Limitations are documented.

### Decide Wazuh integration scope

Labels: `lab`, `wazuh`, `planning`

Goal:

- Define when Wazuh should be added and what it must validate.

Acceptance criteria:

- `lab/wazuh/README.md` lists the first planned Wazuh use case.
- Required resources and expected limitations are documented.
- No heavy service is added without a clear validation purpose.

## Documentation Polish Issues

### Add project walkthrough outline

Labels: `documentation`, `portfolio`

Goal:

- Create a concise walkthrough for reviewers.

Acceptance criteria:

- Walkthrough explains project purpose, current detections, validation status, and next steps.
- It avoids production-readiness claims.

### Add public screenshot set

Labels: `documentation`, `portfolio`

Goal:

- Add a small screenshot set that improves reviewer first impression without implying validation that does not exist.

Acceptance criteria:

- Screenshots are based on real repository files or command output.
- No screenshot shows fake SOC alerts or invented telemetry volume.
- README links to the screenshot set only after the files exist.
