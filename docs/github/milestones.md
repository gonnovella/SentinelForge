# GitHub Milestones

## Purpose

This file defines practical GitHub milestones for SentinelForge.

Milestones are intentionally small and should track work that can be reviewed clearly.

## MVP

Goal:

- Make the current repository easy to review, validate, and navigate.

Suggested issues:

- Add Markdown section validation to `validate_rules.py`.
- Add basic Sigma YAML syntax validation.
- Document sample log field assumptions.
- Add Markdown link checking to CI.

Exit criteria:

- Detection coverage validation works.
- Detection index is easy to find.
- Documentation clearly states current limitations.
- Synthetic sample logs are documented.

## Detection Expansion

Goal:

- Add more high-quality detections without reducing documentation quality.

Suggested issues:

- Add detection template.
- Add Windows password spraying detection.
- Add suspicious service creation detection.

Exit criteria:

- Each new detection includes Sigma, Splunk SPL, Sentinel KQL, and Markdown documentation.
- MITRE ATT&CK mapping is justified.
- False positives, tuning notes, test procedure, expected result, and limitations are included.

## Lab Validation

Goal:

- Move from synthetic review samples toward controlled validation evidence.

Suggested issues:

- Add sample-log validation script.
- Capture first controlled lab event sample.
- Decide Wazuh integration scope.

Exit criteria:

- At least one detection has documented controlled validation evidence.
- Sample log validation catches missing required fields.
- Wazuh scope is documented before adding heavy services.

## Documentation Polish

Goal:

- Improve reviewer experience without overstating maturity.

Suggested issues:

- Add project walkthrough outline.
- Add public screenshots from real repository evidence.
- Review README and CV impact docs after validation work.

Exit criteria:

- A reviewer can understand the project in a few minutes.
- Current capabilities and limitations are clear.
- Portfolio language remains accurate and defensive-use focused.
