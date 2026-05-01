# Testing Playbooks

## Purpose

This document defines practical validation playbooks for the current SentinelForge detections.

Each playbook includes a test scenario, synthetic log requirements, expected trigger, false positive scenario, tuning scenario, and validation checklist.

## Common Rules

- Use isolated lab systems only.
- Use synthetic or sanitized data.
- Do not use real company names, usernames, domains, IP inventories, or credentials.
- Do not mark a detection as validated until actual evidence is captured.
- Record field mapping differences when testing in Splunk, Sentinel, Wazuh, or another backend.

## Windows Brute Force

### Test Scenario

Generate at least 10 failed Windows network or RDP logons for the same account from the same source IP within 10 minutes.

### Synthetic Log Requirements

Sample file:

- `lab/sample-logs/windows_bruteforce_sample.json`

Required fields:

- `EventID` or `EventCode`: `4625`
- `Provider`: `Microsoft-Windows-Security-Auditing`
- `TargetUserName`
- `TargetDomainName`
- `LogonType`: `3` or `10`
- `IpAddress`
- `Status`
- `Computer` or `host`
- `EventData.TargetUserName`
- `EventData.TargetDomainName`
- `EventData.LogonType`
- `EventData.IpAddress`

### Expected Trigger

The detection should return one result when the same `TargetUserName`, `TargetDomainName`, and `IpAddress` reaches at least 10 failures in 10 minutes.

### False Positive Scenario

A user repeatedly enters an old password after a password change, or a service retries stale credentials.

### Tuning Scenario

Exclude known vulnerability scanners or approved service accounts after confirming the activity is expected. Adjust thresholds based on lockout policy and normal authentication volume.

### Validation Checklist

- File coverage passes with `python scripts/validate_rules.py`.
- Sample JSON parses successfully.
- Synthetic sample contains at least 10 matching `4625` events.
- Events use `LogonType` 3 or 10.
- Machine, anonymous, blank, loopback, and dash values are excluded.
- SPL/KQL field names are mapped correctly in the backend being tested.
- Actual output includes account, source IP, and failure count.
- Limitations remain documented.

## Successful Login After Multiple Failures

### Test Scenario

Generate at least 5 failed Windows network or RDP logons for one account and then a successful logon from the same source IP within 15 minutes.

### Synthetic Log Requirements

Sample file:

- `lab/sample-logs/windows_bruteforce_sample.json`

Required fields:

- `EventID` or `EventCode`: `4625` and `4624`
- `Provider`: `Microsoft-Windows-Security-Auditing`
- `TargetUserName`
- `TargetDomainName`
- `LogonType`: `3` or `10`
- `IpAddress`
- `Computer` or `host`
- `TimeGenerated` or `_time`
- `EventData.TargetUserName`
- `EventData.TargetDomainName`
- `EventData.LogonType`
- `EventData.IpAddress`

### Expected Trigger

The detection should return the successful login event with at least 5 preceding failed logons for the same account, domain, and source IP within 15 minutes.

### False Positive Scenario

A real user mistypes a password several times, then successfully logs in. Password managers and service accounts may also retry stale credentials before recovery.

### Tuning Scenario

Increase the failure threshold for noisy environments. Consider raising severity only when the source IP is unusual, external, or not historically associated with the account.

### Validation Checklist

- File coverage passes.
- Sample JSON parses successfully.
- Synthetic sample includes both `4625` and `4624`.
- Failure events occur before the success event.
- Same `TargetUserName`, `TargetDomainName`, and `IpAddress` are used.
- Backend time handling is confirmed.
- Actual output includes success time, account, source IP, and failure count.
- Detection is not described as compromise without additional evidence.

## PowerShell Encoded Command

### Test Scenario

Run a benign PowerShell encoded command in an isolated lab with process command-line logging enabled.

Example test command:

```powershell
powershell.exe -NoProfile -EncodedCommand VwByAGkAdABlAC0ATwB1AHQAcAB1AHQAIAAiAHMAZQBuAHQAaQBuAGUAbABmAG8AcgBnAGUALQB0AGUAcwB0ACIA
```

### Synthetic Log Requirements

Sample file:

- `lab/sample-logs/powershell_encoded_command_sample.json`

Required fields:

- `EventID` or `EventCode`: `4688` or Sysmon `1`
- `Provider`: Windows Security auditing or Sysmon
- `Image` or `NewProcessName`
- `CommandLine`
- `ParentImage`
- `User` or `SubjectUserName`
- `Computer` or `host`
- `EventData.CommandLine`
- `EventData.NewProcessName` or `EventData.Image`

### Expected Trigger

The detection should return the process creation event where `powershell.exe` or `pwsh.exe` includes `-enc`, `-EncodedCommand`, `/enc`, or `/EncodedCommand`.

### False Positive Scenario

An endpoint management tool or approved deployment script uses encoded PowerShell for legitimate automation.

### Tuning Scenario

Allowlist known deployment tooling only after reviewing parent process, user context, command content, and source host. Consider adding script block logging for richer context.

### Validation Checklist

- File coverage passes.
- Sample JSON parses successfully.
- Command-line logging is enabled for lab testing.
- Process image ends with `powershell.exe` or `pwsh.exe`.
- Command line contains a supported encoded command argument.
- Parent process and user are captured for triage.
- Actual output includes process image and command line.
- Limitation about missing `-e` alias remains documented.

## New Local Administrator Account

### Test Scenario

Create a temporary local account and add it to the built-in local Administrators group within 30 minutes in an isolated lab.

Example test commands:

```cmd
net user sf_test_admin TempP@ssw0rd! /add
net localgroup Administrators sf_test_admin /add
net localgroup Administrators sf_test_admin /delete
net user sf_test_admin /delete
```

### Synthetic Log Requirements

Sample file:

- `lab/sample-logs/local_admin_creation_sample.json`

Required fields:

- `EventID` or `EventCode`: `4720` and `4732`
- `Provider`: `Microsoft-Windows-Security-Auditing`
- `TargetUserName`
- `TargetDomainName`
- `TargetSid`
- `MemberName`
- `MemberSid`
- `SubjectUserName`
- `Computer` or `host`
- `EventData.TargetSid`
- `EventData.MemberSid`

### Expected Trigger

The detection should return the account creation and administrator group addition when the created account `TargetSid` matches the group-addition `MemberSid`, and the group `TargetSid` is `S-1-5-32-544`.

### False Positive Scenario

Helpdesk or endpoint management activity creates a temporary local administrator for approved support.

### Tuning Scenario

Tune by approved provisioning actors, managed support workflows, and change windows. Do not suppress all local admin additions globally.

### Validation Checklist

- File coverage passes.
- Sample JSON parses successfully.
- Synthetic sample includes both `4720` and `4732`.
- `4720 TargetSid` matches `4732 MemberSid`.
- `4732 TargetSid` equals `S-1-5-32-544`.
- Events occur on the same host within 30 minutes.
- Actual output includes account SID, account name, host, and actor.
- Existing-account admin additions are documented as a limitation.

## Suspicious Scheduled Task Creation

### Test Scenario

Create a scheduled task in an isolated lab where the task action uses PowerShell encoded command syntax, then remove the task.

Example test commands:

```cmd
schtasks /Create /TN SentinelForgeTest /TR "powershell.exe -NoProfile -EncodedCommand VwByAGkAdABlAC0ATwB1AHQAcAB1AHQAIAAiAHMAZQBuAHQAaQBuAGUAbABmAG8AcgBnAGUALQB0AGUAcwB0ACIA" /SC ONCE /ST 23:59
schtasks /Delete /TN SentinelForgeTest /F
```

### Synthetic Log Requirements

Sample file:

- `lab/sample-logs/scheduled_task_creation_sample.json`

Required fields:

- `EventID` or `EventCode`: `4698`
- `Provider`: `Microsoft-Windows-Security-Auditing`
- `TaskName`
- `TaskContent`
- `SubjectUserName`
- `SubjectDomainName`
- `Computer` or `host`
- `EventData.TaskName`
- `EventData.TaskContent`

### Expected Trigger

The detection should return the task creation event when `TaskContent` contains PowerShell, encoded command arguments, suspicious interpreters, LOLBins, or user-writable paths.

### False Positive Scenario

Legitimate installers, patching tools, backup agents, or endpoint management platforms create scheduled tasks with script interpreters.

### Tuning Scenario

Tune by trusted task names, trusted management accounts, expected software publishers, and approved maintenance windows. Keep tasks running from user-writable paths high priority until reviewed.

### Validation Checklist

- File coverage passes.
- Sample JSON parses successfully.
- Event ID is `4698`.
- `TaskContent` includes the suspicious action.
- Actor fields are present.
- Actual output includes task name, actor, host, and task content.
- Detection is documented as task creation only, not task execution.

## Validation Result Template

Use this template when adding validation notes:

```text
Detection:
Validation level:
Data source:
Data type: synthetic | lab-captured | live
Backend/tool:
Test date:
Test steps:
Expected result:
Actual result:
False positive notes:
Tuning notes:
Limitations:
Evidence path:
```
