# Validation Framework

## Purpose

This framework defines how SentinelForge detections should move from documented draft rules toward credible validation evidence.

The goal is practical detection engineering. A detection should not be treated as validated just because matching files exist or synthetic logs were created.

## Validation Levels

| Level | Status | Meaning |
| --- | --- | --- |
| L0 | Draft | Detection logic and documentation exist, but no structured validation has been performed. |
| L1 | Repository coverage checked | Matching Sigma, Splunk SPL, Sentinel KQL, and Markdown files exist. |
| L2 | Synthetic sample reviewed | Synthetic logs contain the required fields and should trigger the intended logic. |
| L3 | Parser/query checked | Sigma, SPL, or KQL has been parsed or executed in a relevant tool without syntax errors. |
| L4 | Controlled lab validated | Detection has triggered on lab-captured telemetry with documented steps and expected output. |
| L5 | Environment tuned | Detection has been reviewed against benign activity and tuned for a specific environment. |

Current project status:

- The initial detections are at L1.
- Synthetic samples are available for L2 review.
- No detection should be described as L3, L4, or L5 yet.

## Evidence Requirements

Every validation record should include:

- Detection name.
- Detection version or commit reference.
- Validation level.
- Data source used.
- Whether data is synthetic, lab-captured, or live.
- Commands or steps performed.
- Expected result.
- Actual result.
- False positive notes.
- Limitations.

## Validation Workflow

1. Confirm file coverage with `scripts/validate_rules.py`.
2. Confirm sample JSON parses with `python -m json.tool`.
3. Review whether sample logs contain required fields.
4. Parse or execute the Sigma/SPL/KQL in the relevant tool.
5. Generate controlled lab telemetry when possible.
6. Compare expected and actual results.
7. Document evidence in the detection writeup or a future validation notes file.
8. Update validation status only after evidence exists.

## Validation Evidence Types

### Synthetic Sample Review

Use for:

- Field presence checks.
- Parser testing.
- Demonstrating expected event shape.

Do not use for:

- Claiming a detection works in a SIEM.
- Measuring false positives.
- Proving lab validation.

### Controlled Lab Telemetry

Use for:

- Testing detection behavior against events generated in an isolated lab.
- Capturing expected trigger evidence.
- Building credible screenshots.

Requirements:

- Document test commands.
- Remove or sanitize sensitive data.
- Record event IDs and fields.
- Store only safe sample evidence.

### SIEM Query Execution

Use for:

- Confirming SPL and KQL syntax.
- Checking field extraction assumptions.
- Comparing query output to expected results.

Requirements:

- Identify backend and data source.
- Document query changes if field names differ.
- Record limitations when backend behavior differs.

## Current Sample Log Mapping

| Detection | Sample Log |
| --- | --- |
| Windows brute force | `lab/sample-logs/windows_bruteforce_sample.json` |
| Successful login after multiple failures | `lab/sample-logs/windows_bruteforce_sample.json` |
| PowerShell encoded command | `lab/sample-logs/powershell_encoded_command_sample.json` |
| New local administrator account | `lab/sample-logs/local_admin_creation_sample.json` |
| Suspicious scheduled task creation | `lab/sample-logs/scheduled_task_creation_sample.json` |

## Validation Checklist

Use this checklist before raising a detection's validation status:

- Detection files exist in all required formats.
- Detection document includes required sections.
- Required telemetry fields are explicit.
- Synthetic or lab data source is documented.
- Expected trigger is documented.
- False positive scenario is documented.
- Tuning scenario is documented.
- Query or rule has been checked in the relevant backend where claimed.
- Limitations are still accurate after testing.

## Limitations

- This framework does not replace real SIEM testing.
- Synthetic logs are useful but weak evidence.
- Different Windows collectors may use different field names.
- Sigma correlation support varies by backend.
- Splunk and Sentinel queries may require local field mapping changes.

## Next Steps

- Add sample-log field validation.
- Add required Markdown section validation.
- Add Sigma YAML parsing.
- Validate one detection end to end with controlled telemetry.
