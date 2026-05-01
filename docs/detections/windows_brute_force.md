# Windows Brute Force

## Title

Windows Brute Force Against Single Account

## Objective

Detect repeated failed Windows network or RDP logons for the same account from the same source IP within a short time window.

## Required Telemetry

- Windows Security Event ID 4625.
- LogonType field, limited to network logon 3 and remote interactive logon 10.
- TargetUserName, TargetDomainName, IpAddress, Status, and host/computer context.
- Splunk assumes Windows event fields are extracted from `WinEventLog:Security`.
- Sentinel KQL assumes the `WindowsEvent` table with `EventData` fields from Windows Security logs.

## Detection Logic

Count failed logons where:

- EventID is 4625.
- LogonType is 3 or 10.
- TargetUserName is not a machine account, anonymous logon, blank, or dash.
- IpAddress is not blank, loopback, or dash.
- The same TargetUserName, TargetDomainName, and IpAddress has at least 10 failures in 10 minutes.

## Query or Rule

- Sigma: `detections/sigma/windows_brute_force.yml`
- Splunk SPL: `detections/splunk/windows_brute_force.spl`
- Microsoft Sentinel KQL: `detections/sentinel-kql/windows_brute_force.kql`

## MITRE ATT&CK Mapping

- T1110.001 - Brute Force: Password Guessing

## False Positives

- Users repeatedly entering an old or expired password.
- Misconfigured services retrying stale credentials.
- Approved password audit or vulnerability scanning activity.

## Tuning Notes

- Adjust the threshold based on account lockout policy and baseline authentication volume.
- Consider excluding known scanner IPs or managed service accounts after review.
- Separate thresholds for VPN, RDP, and internal SMB authentication may reduce noise.

## Test Procedure

In an isolated lab, generate at least 10 failed network or RDP logons for the same test account from the same source IP within 10 minutes. Confirm Windows Security Event ID 4625 is collected with TargetUserName, IpAddress, and LogonType.

## Expected Result

The detection returns one result for the test account and source IP with `failure_count` greater than or equal to 10.

## Limitations

- This does not detect distributed password spraying across many accounts.
- Missing or normalized-away IpAddress fields will reduce fidelity.
- Some authentication sources may log failures outside Windows Security logs.
