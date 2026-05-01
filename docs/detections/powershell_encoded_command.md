# PowerShell Encoded Command

## Title

PowerShell Encoded Command Execution

## Objective

Detect PowerShell or PowerShell Core launched with an encoded command argument.

## Required Telemetry

- Process creation telemetry from Windows Security Event ID 4688 with command line auditing enabled, or Sysmon Event ID 1.
- Process image field such as Image or NewProcessName.
- CommandLine field.
- Parent process and user fields are useful for triage but not required for matching.
- Splunk assumes process creation fields are extracted from Windows Security or Sysmon logs.
- Sentinel KQL assumes the `WindowsEvent` table with `EventData` fields.

## Detection Logic

Match process creation events where:

- The process image ends with `powershell.exe` or `pwsh.exe`.
- The command line contains `-enc`, `-EncodedCommand`, `/enc`, or `/EncodedCommand` as an argument.

## Query or Rule

- Sigma: `detections/sigma/powershell_encoded_command.yml`
- Splunk SPL: `detections/splunk/powershell_encoded_command.spl`
- Microsoft Sentinel KQL: `detections/sentinel-kql/powershell_encoded_command.kql`

## MITRE ATT&CK Mapping

- T1059.001 - Command and Scripting Interpreter: PowerShell

## False Positives

- Administrative scripts using encoded PowerShell for legitimate deployment tasks.
- Software deployment platforms wrapping PowerShell commands.
- Security testing activity.

## Tuning Notes

- Review parent process and user context before suppressing alerts.
- Allowlist specific deployment tools only when the encoded command content and source are understood.
- Consider enriching with script block logging if available.

## Test Procedure

In an isolated lab with process command line logging enabled, run a benign encoded PowerShell command:

```powershell
powershell.exe -NoProfile -EncodedCommand VwByAGkAdABlAC0ATwB1AHQAcAB1AHQAIAAiAHMAZQBuAHQAaQBuAGUAbABmAG8AcgBnAGUALQB0AGUAcwB0ACIA
```

## Expected Result

The detection returns the PowerShell process creation event with the encoded command in the command line.

## Limitations

- The Sigma rule intentionally avoids the very short `-e` alias to reduce false positives.
- Encoded commands may be missed if command line logging is disabled.
- Renamed PowerShell binaries may require OriginalFileName or hash enrichment to detect reliably.
