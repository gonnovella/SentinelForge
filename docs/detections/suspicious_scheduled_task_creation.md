# Suspicious Scheduled Task Creation

## Title

Suspicious Scheduled Task Creation

## Objective

Detect scheduled task creation where the task action references common script interpreters, LOLBins, encoded PowerShell, or user-writable paths.

## Required Telemetry

- Windows Security Event ID 4698.
- TaskName and TaskContent fields.
- SubjectUserName and SubjectDomainName for actor context.
- Splunk assumes Windows event fields are extracted from `WinEventLog:Security`; it falls back to raw event text for TaskContent matching.
- Sentinel KQL assumes the `WindowsEvent` table with `EventData` fields from Windows Security logs.

## Detection Logic

Match scheduled task creation events where:

- EventID is 4698.
- TaskContent contains a suspicious interpreter or LOLBin such as PowerShell, cmd, wscript, cscript, mshta, rundll32, or regsvr32.
- Or TaskContent contains encoded PowerShell arguments.
- Or TaskContent references user-writable paths such as AppData, Temp, Users\Public, or ProgramData.

## Query or Rule

- Sigma: `detections/sigma/suspicious_scheduled_task_creation.yml`
- Splunk SPL: `detections/splunk/suspicious_scheduled_task_creation.spl`
- Microsoft Sentinel KQL: `detections/sentinel-kql/suspicious_scheduled_task_creation.kql`

## MITRE ATT&CK Mapping

- T1053.005 - Scheduled Task/Job: Scheduled Task

## False Positives

- Legitimate software installers creating scheduled tasks.
- Endpoint management, patching, or backup tooling.
- Approved administrative automation.

## Tuning Notes

- Tune by known task names, approved software publishers, or trusted management accounts.
- Investigate tasks running from user-writable directories before suppressing.
- Consider raising severity when the task runs as SYSTEM or uses encoded PowerShell.

## Test Procedure

In an isolated lab with task creation auditing enabled, create and remove a benign scheduled task:

```cmd
schtasks /Create /TN SentinelForgeTest /TR "powershell.exe -NoProfile -EncodedCommand VwByAGkAdABlAC0ATwB1AHQAcAB1AHQAIAAiAHMAZQBuAHQAaQBuAGUAbABmAG8AcgBnAGUALQB0AGUAcwB0ACIA" /SC ONCE /ST 23:59
schtasks /Delete /TN SentinelForgeTest /F
```

## Expected Result

The detection returns the task creation event with the task name, creating account, and task content containing PowerShell encoded command usage.

## Limitations

- Event ID 4698 must include TaskContent for this rule to work as written.
- This does not detect task execution; it detects task creation.
- Legitimate administrative scheduled tasks may use the same interpreters and require environment-specific tuning.
