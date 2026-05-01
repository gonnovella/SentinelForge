# Testing Lab Notes

## Purpose

This folder is reserved for validation notes, test outputs, and future evidence from controlled SentinelForge detection testing.

It should help prove that detections work against realistic telemetry without pretending synthetic logs are live validation.

## Current Status

- No lab-captured validation evidence is stored here yet.
- Synthetic samples are stored under `lab/sample-logs/`.
- Test procedures are documented in `docs/testing-playbooks.md`.
- Validation levels are defined in `docs/validation-framework.md`.

## What Belongs Here

Acceptable future content:

- Sanitized validation notes.
- Command output from controlled tests.
- Backend parser notes.
- Query result summaries.
- Field mapping observations.
- Screenshots only after they show real controlled evidence.

Do not store:

- Real credentials.
- Real company domains, usernames, or hostnames.
- Sensitive logs.
- Unsanitized production telemetry.
- Claims of validation without evidence.

## Suggested Workflow

1. Select one detection from `docs/testing-playbooks.md`.
2. Confirm synthetic sample fields match the detection requirements.
3. Generate controlled telemetry in an isolated lab.
4. Run the detection query or rule in the relevant backend.
5. Record expected and actual results.
6. Document false positive and tuning observations.
7. Update the detection documentation only after evidence exists.

## Evidence Naming

Use simple filenames when evidence is added later:

```text
<detection_slug>-validation-notes.md
<detection_slug>-query-output.txt
<detection_slug>-field-mapping.md
```

Examples:

```text
powershell_encoded_command-validation-notes.md
new_local_administrator_account-query-output.txt
```

## Current Validation Priority

Start with one detection before expanding:

1. PowerShell encoded command.
2. New local administrator account.
3. Windows brute force.
4. Successful login after multiple failures.
5. Suspicious scheduled task creation.

PowerShell encoded command is the best first candidate because it has a simple test command and process creation telemetry is easier to reason about than correlation-heavy authentication logic.

## Limitations

- This folder does not make the current detections validated.
- Synthetic sample logs are useful for field review, not proof.
- Backend-specific parsing differences must be documented when testing starts.
