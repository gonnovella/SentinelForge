# Detection Methodology

## Purpose

This methodology defines how detections should be created, documented, reviewed, and later validated in SentinelForge.

The goal is to show practical detection engineering judgment, not just collect queries.

## Detection Lifecycle

1. Define the behavior to detect.
2. Map the behavior to MITRE ATT&CK when appropriate.
3. Identify the required telemetry source.
4. Confirm the fields needed for the logic.
5. Write the initial rule or query.
6. Document false positives and limitations.
7. Define a test procedure and expected result.
8. Translate to other SIEM formats only after the core logic is clear.
9. Validate with sample or lab data before marking complete.

## Required Detection Sections

Each detection must include:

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

## Telemetry Requirements

Telemetry must be explicit. A detection should state the log source, event type, and required fields.

Examples of acceptable telemetry descriptions:

- Windows Security events with process creation fields.
- Sysmon process creation events with command line and parent process fields.
- Cloud audit logs with actor, action, source IP, and result fields.

If required fields are not available, the detection should be marked as limited or planned.

## Rule Quality Checklist

- The detection objective is clear.
- The required telemetry is realistic.
- Field names are tied to a known source or format.
- The query avoids unsupported assumptions.
- False positives are documented.
- Tuning guidance explains how an analyst could reduce noise.
- The expected result is testable.
- ATT&CK mapping is specific enough to be useful.

## False Positives and Tuning

False positives are part of the detection, not an afterthought. Each detection should describe expected benign causes and practical tuning options.

Tuning notes may include:

- Known administrative tools.
- Approved scripts or service accounts.
- Expected maintenance windows.
- Environment-specific allowlists.
- Threshold adjustments.

## Validation Standard

A detection should not be marked complete until there is a test procedure and expected result.

Validation can be performed with:

- Controlled lab activity.
- Clearly documented sample logs.
- Reviewed query logic when live validation is not yet available.

If validation is not possible yet, document that limitation directly.

## Limitations

- MITRE ATT&CK mapping does not prove detection quality by itself.
- Query translations may change behavior between SIEMs.
- Sample logs must not be treated as production evidence.
- Detection logic should be reviewed again when telemetry schemas change.
