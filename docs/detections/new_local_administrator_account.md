# New Local Administrator Account

## Title

New Local Administrator Account

## Objective

Detect a newly created Windows account that is added to the built-in local Administrators group within 30 minutes.

## Required Telemetry

- Windows Security Event ID 4720 for account creation.
- Windows Security Event ID 4732 for member added to a local security-enabled group.
- TargetSid from Event ID 4720.
- MemberSid and TargetSid from Event ID 4732.
- TargetSid value `S-1-5-32-544` identifies the built-in Administrators group and avoids relying on localized group names.
- Splunk assumes Windows event fields are extracted from `WinEventLog:Security`.
- Sentinel KQL assumes the `WindowsEvent` table with `EventData` fields from Windows Security logs.

## Detection Logic

Correlate events where:

- EventID 4720 creates a new account and provides the new account TargetSid.
- EventID 4732 adds a member to the built-in Administrators group where TargetSid is `S-1-5-32-544`.
- The 4732 MemberSid matches the 4720 TargetSid.
- The group addition occurs within 30 minutes of account creation on the same host.

## Query or Rule

- Sigma: `detections/sigma/new_local_administrator_account.yml`
- Splunk SPL: `detections/splunk/new_local_administrator_account.spl`
- Microsoft Sentinel KQL: `detections/sentinel-kql/new_local_administrator_account.kql`

## MITRE ATT&CK Mapping

- T1136.001 - Create Account: Local Account

## False Positives

- Approved local administrator provisioning.
- Break-glass or support account creation.
- Helpdesk activity during maintenance.

## Tuning Notes

- Alert severity should remain high unless account provisioning is tightly controlled and audited.
- Add approved provisioning actors only after change-management validation.
- Review whether the account was disabled or removed after the maintenance window.

## Test Procedure

In an isolated lab, create a temporary local test account, add it to the local Administrators group, then remove it after testing:

```cmd
net user sf_test_admin TempP@ssw0rd! /add
net localgroup Administrators sf_test_admin /add
net localgroup Administrators sf_test_admin /delete
net user sf_test_admin /delete
```

## Expected Result

The detection returns the created account SID, account name, host, creator, and administrator group addition event within the 30-minute window.

## Limitations

- If account creation and group addition are not both collected, full correlation is not possible.
- This does not detect an existing account added to Administrators unless the single 4732 event is reviewed separately.
- Domain administrator group changes require different event logic and group identifiers.
