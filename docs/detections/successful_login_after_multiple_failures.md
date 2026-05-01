# Successful Login After Multiple Failures

## Title

Successful Windows Login After Multiple Failures

## Objective

Detect a successful Windows network or RDP logon after repeated failed logons for the same account and source IP.

## Required Telemetry

- Windows Security Event IDs 4625 and 4624.
- LogonType field, limited to network logon 3 and remote interactive logon 10.
- TargetUserName, TargetDomainName, IpAddress, and host/computer context.
- Splunk assumes Windows event fields are extracted from `WinEventLog:Security`.
- Sentinel KQL assumes the `WindowsEvent` table with `EventData` fields from Windows Security logs.

## Detection Logic

Correlate authentication events where:

- At least 5 failed logons occur for the same TargetUserName, TargetDomainName, and IpAddress within 15 minutes.
- A successful logon for the same TargetUserName, TargetDomainName, and IpAddress follows within the same 15-minute window.
- Machine accounts, anonymous logons, blank source IPs, loopback source IPs, and dash values are excluded.

## Query or Rule

- Sigma: `detections/sigma/successful_login_after_multiple_failures.yml`
- Splunk SPL: `detections/splunk/successful_login_after_multiple_failures.spl`
- Microsoft Sentinel KQL: `detections/sentinel-kql/successful_login_after_multiple_failures.kql`

## MITRE ATT&CK Mapping

- T1110.001 - Brute Force: Password Guessing
- T1078 - Valid Accounts

## False Positives

- Users mistyping passwords before a normal successful login.
- Password managers retrying stale credentials.
- Services recovering after a credential update.

## Tuning Notes

- Increase the failure threshold for noisy environments.
- Add allowlists for known service accounts only after confirming expected behavior.
- Consider raising severity when the source IP is external, unusual, or not previously associated with the account.

## Test Procedure

In an isolated lab, generate at least 5 failed network or RDP logons for a test account and then perform a successful logon from the same source IP within 15 minutes.

## Expected Result

The detection returns the successful login with the preceding failure count, account, source IP, and time range of the failures.

## Limitations

- Sigma correlation support varies by backend.
- This detection does not prove account compromise without additional context.
- If the source IP is missing or replaced by a proxy/NAT address, correlation quality is reduced.
