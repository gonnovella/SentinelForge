# Windows Brute Force Detection Case Study

## Problem

Windows authentication failures are common in enterprise environments, but repeated failures against the same account from the same source can indicate password guessing, RDP brute force, or misconfigured automation repeatedly retrying stale credentials.

The detection challenge is to separate meaningful brute-force behavior from normal authentication noise without relying on fields that may not exist in every SIEM pipeline.

## Detection Objective

Detect repeated failed Windows network or remote interactive logons for the same account from the same source IP within a short time window.

The current SentinelForge rule focuses on:

- Windows Security Event ID `4625`.
- Logon type `3` for network logon.
- Logon type `10` for remote interactive/RDP logon.
- At least `10` failures in `10` minutes.
- Grouping by `TargetUserName`, `TargetDomainName`, and `IpAddress`.

This is designed to identify concentrated password guessing against one account. It is not intended to detect broad password spraying across many accounts.

## Telemetry

Required telemetry:

- Windows Security logs.
- Event ID `4625` for failed logon.
- `LogonType`.
- `TargetUserName`.
- `TargetDomainName`.
- `IpAddress`.
- `Status`.
- Host or computer context.

Current field assumptions:

- Sigma source: Windows Security log semantics.
- Splunk: extracted Windows event fields from `WinEventLog:Security`, including `EventCode`, `TargetUserName`, `TargetDomainName`, `LogonType`, `IpAddress`, and `Status`.
- Microsoft Sentinel: `WindowsEvent` table with `EventData` fields from Windows Security logs.

Limitations:

- Field names may differ depending on collection method, parser, connector, or Technology Add-on.
- Missing `IpAddress` values reduce confidence because grouping depends on source IP.
- Authentication failures from non-Windows identity providers are outside this detection's scope.

## Sigma Logic

Rule reference:

- [Sigma rule](../../detections/sigma/windows_brute_force.yml)

The Sigma content is modeled in two parts:

1. A base failed-logon selection for Windows Security Event ID `4625` with logon type `3` or `10`.
2. A correlation rule that counts matching failures by account, domain, and source IP over a `10m` window.

Important filters:

- Exclude machine accounts ending in `$`.
- Exclude anonymous, blank, and dash usernames.
- Exclude blank, loopback, and dash source IP values.

The detection threshold is:

```text
same TargetUserName + TargetDomainName + IpAddress
>= 10 failed logons
within 10 minutes
```

Detection engineering note:

This rule is intentionally scoped to a high-signal pattern: repeated failures against one account from one source. That makes it less broad than a generic "many failed logons" rule, but it also means distributed spraying can evade it.

## SPL Translation

Query reference:

- [Splunk SPL](../../detections/splunk/windows_brute_force.spl)

The SPL translation keeps the Sigma intent by:

- Searching Windows Security events with `EventCode=4625`.
- Limiting to `LogonType IN (3,10)`.
- Filtering machine, anonymous, blank, local, and loopback sources.
- Binning time into `10m` windows.
- Counting failures by `_time`, `TargetUserName`, `TargetDomainName`, and `IpAddress`.
- Returning rows where `failure_count >= 10`.

Key translation consideration:

Splunk does not guarantee identical field extraction across every Windows ingestion setup. The current query assumes Windows Security fields are extracted as top-level fields from `WinEventLog:Security`.

## KQL Translation

Query reference:

- [Microsoft Sentinel KQL](../../detections/sentinel-kql/windows_brute_force.kql)

The KQL translation keeps the same behavior by:

- Reading from `WindowsEvent`.
- Filtering the Security Auditing provider.
- Selecting `EventID == 4625`.
- Extracting required fields from `EventData`.
- Filtering `LogonType` to `3` and `10`.
- Excluding low-value usernames and source IP values.
- Summarizing failures by `bin(TimeGenerated, 10m)`, account, domain, and source IP.
- Returning groups where `failure_count >= 10`.

Key translation consideration:

Some Sentinel workspaces may use `SecurityEvent` or custom-normalized tables instead of `WindowsEvent`. In those environments, the query must be adapted to the actual schema before use.

## MITRE Mapping

Mapped technique:

- `T1110.001` - Brute Force: Password Guessing

Justification:

The detection identifies repeated failed authentication attempts against the same Windows account from the same source, which is consistent with password guessing behavior.

Mapping boundary:

This detection does not prove compromise. It identifies a suspicious authentication pattern that should be investigated with surrounding logon success, source host, account history, and business context.

## False Positives

Expected false positive sources:

- Users repeatedly entering an old or expired password.
- Misconfigured services retrying stale credentials.
- Password managers or scripts using outdated credentials.
- Vulnerability scanners or approved password audit activity.
- Remote access clients reconnecting with cached credentials.

Analyst review should check:

- Whether the source IP is known and expected.
- Whether the target account is human, service, privileged, or shared.
- Whether failures are followed by Event ID `4624` success from the same source.
- Whether the status code indicates bad password, disabled account, locked account, or another condition.

## Tuning

Recommended tuning options:

- Adjust the threshold from `10` failures based on account lockout policy and normal authentication volume.
- Maintain reviewed allowlists for known scanners or managed security tools.
- Use separate thresholds for VPN, RDP, SMB, and internal service authentication if telemetry supports it.
- Add account criticality context so privileged accounts can use a lower threshold.
- Suppress known misconfigured services only after ownership and remediation are documented.

Tuning should not remove the core grouping by account and source IP unless the detection objective changes.

## Validation

Current repository validation:

- The detection has matching Sigma, Splunk SPL, Sentinel KQL, documentation, and synthetic sample telemetry.
- `scripts/validate_rules.py` checks file coverage for this detection.
- Synthetic sample log: [windows_bruteforce_sample.json](../../lab/sample-logs/windows_bruteforce_sample.json)

Synthetic test expectation:

- The sample contains 10 failed RDP logons for the same synthetic account and source IP within 10 minutes.
- The expected result is one grouped detection result with `failure_count >= 10`.

Current limitation:

- This detection has not yet been validated against live Splunk or Sentinel backend execution in this repository.
- Synthetic logs demonstrate field assumptions and expected grouping, but they do not prove parser compatibility or operational accuracy.

Recommended next validation:

1. Generate controlled failed RDP or network logons in an isolated Windows lab.
2. Confirm Event ID `4625` includes the required fields.
3. Ingest the events into one target backend.
4. Run the target query without changing detection intent.
5. Capture the result and document parser or field adjustments.

## Lessons Learned

- A useful brute-force detection needs a time window and grouping strategy, not just a count of all failed logons.
- Field availability matters as much as detection logic. `IpAddress`, `TargetUserName`, and `LogonType` must be present and reliable.
- Sigma can express the detection concept, but correlation behavior still needs careful backend translation.
- SPL and KQL translations should preserve the same grouping and threshold before adding backend-specific optimizations.
- Synthetic logs are helpful for design review, but controlled lab telemetry is required before claiming validation.
- Honest limitations make the detection more credible than overstating readiness.
