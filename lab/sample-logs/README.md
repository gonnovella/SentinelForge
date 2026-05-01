# Sample Logs

## Purpose

This folder contains controlled synthetic sample telemetry used to review SentinelForge detections.

The logs are not collected from a real host. They use synthetic users, hostnames, SIDs, and documentation-only IP address ranges.

## Files

### windows_bruteforce_sample.json

Supports:

- Windows brute force.
- Successful login after multiple failures.

Contains ten synthetic Windows Security 4625 RDP failures for `sf_lab_user` from `198.51.100.24`, followed by one synthetic 4624 success from the same account and source IP.

### powershell_encoded_command_sample.json

Supports:

- PowerShell encoded command.

Contains one synthetic Windows Security 4688 process creation event for `powershell.exe` with an encoded command argument.

### local_admin_creation_sample.json

Supports:

- New local administrator account.

Contains one synthetic Windows Security 4720 account creation event and one synthetic 4732 event adding the same SID to the built-in Administrators group `S-1-5-32-544`.

### scheduled_task_creation_sample.json

Supports:

- Suspicious scheduled task creation.

Contains one synthetic Windows Security 4698 scheduled task creation event with a PowerShell encoded command action.

## Field Model

The samples include both:

- Flattened fields used by the Splunk examples, such as `EventCode`, `TargetUserName`, `IpAddress`, and `CommandLine`.
- `EventData` objects used by the Microsoft Sentinel KQL examples.

## How To Review

Validate that the repository still has complete detection coverage:

```powershell
python scripts/validate_rules.py
```

Confirm the JSON files parse:

```powershell
python -m json.tool lab/sample-logs/windows_bruteforce_sample.json
python -m json.tool lab/sample-logs/powershell_encoded_command_sample.json
python -m json.tool lab/sample-logs/local_admin_creation_sample.json
python -m json.tool lab/sample-logs/scheduled_task_creation_sample.json
```

## Limitations

- These logs are synthetic and are intended for review, demonstrations, and parser testing.
- Do not treat sample logs as production evidence.
- Do not invent fields to make detections pass.
- These files do not prove that the detections work in a live SIEM.
- Timestamp and ingestion behavior may differ between Splunk, Sentinel, Wazuh, and other tools.

## Next Steps

- Use these samples to build a small local validation workflow.
- Add notes when a query is tested against a real SIEM parser or controlled lab source.
