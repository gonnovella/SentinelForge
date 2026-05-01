# Attack Simulation Roadmap

## Purpose

This roadmap defines how SentinelForge detections can be validated against realistic, controlled attack simulation.

The focus is defensive detection engineering. Simulation should happen only in isolated lab systems owned by the tester, with synthetic or sanitized data, documented cleanup, and no production impact.

## Current Status

SentinelForge currently has:

- Five draft Windows detections.
- Synthetic sample logs for early review.
- Testing playbooks.
- A validation framework.
- A minimal Docker lab foundation.

SentinelForge does not yet have:

- Lab-captured telemetry evidence.
- Executed Atomic Red Team tests.
- Validated Wazuh, Splunk, or Sentinel results.
- A full Windows lab automation workflow.

## Atomic Red Team Integration Strategy

Atomic Red Team should be used as a controlled validation source after the detection logic and required telemetry are understood.

Recommended approach:

1. Start with one detection, not the full catalog.
2. Review the relevant Atomic test manually before execution.
3. Confirm the test is safe for an isolated lab host.
4. Confirm required Windows auditing is enabled.
5. Run the test with a clearly named lab account.
6. Capture generated telemetry.
7. Run the matching Sigma/SPL/KQL detection where possible.
8. Record expected result, actual result, field gaps, and cleanup status.
9. Update validation notes only after evidence exists.

Operational rules:

- Use isolated Windows lab systems.
- Do not run tests on production endpoints.
- Do not use real credentials, domains, usernames, or company names.
- Prefer tests with cleanup support.
- Capture before/after state when persistence is tested.
- Document test IDs, commands, timestamps, and observed event IDs.

## Windows-Focused Validation

Initial validation should focus on Windows Security and process creation telemetry because the current detection pack depends on:

- Windows Security Event ID 4625.
- Windows Security Event ID 4624.
- Windows Security Event ID 4688, or Sysmon Event ID 1.
- Windows Security Event ID 4720.
- Windows Security Event ID 4732.
- Windows Security Event ID 4698.

Minimum Windows audit requirements:

- Account logon/logon auditing.
- Account management auditing.
- Process creation auditing with command-line capture.
- Scheduled task creation auditing.

Optional enrichment:

- Sysmon process creation.
- PowerShell script block logging.
- PowerShell module logging.
- Wazuh agent collection once the lab matures.

## PowerShell Tests

Mapped detection:

- [PowerShell Encoded Command](detections/powershell_encoded_command.md)

Simulation goal:

- Generate a process creation event where `powershell.exe` or `pwsh.exe` runs with an encoded command argument.

Atomic Red Team strategy:

- Review PowerShell technique tests under `T1059.001`.
- Prefer a benign encoded command that writes harmless output.
- Confirm the test generates command-line telemetry.
- Confirm parent process and user context are captured.

Expected telemetry:

- Event ID 4688 or Sysmon Event ID 1.
- Process image ending in `powershell.exe` or `pwsh.exe`.
- Command line containing `-EncodedCommand`, `-enc`, `/EncodedCommand`, or `/enc`.

Validation evidence to capture:

- Process creation event.
- Detection output.
- Command-line field.
- Parent process.
- Lab username and host.
- Cleanup confirmation if any test artifacts are created.

MVP status:

- Best first Atomic-style validation target because it is simple and does not require correlation.

## Persistence Tests

Mapped detections:

- [New Local Administrator Account](detections/new_local_administrator_account.md)
- [Suspicious Scheduled Task Creation](detections/suspicious_scheduled_task_creation.md)

Simulation goals:

- Create a local account and add it to the built-in Administrators group.
- Create a scheduled task with suspicious but benign execution content.

Atomic Red Team strategy:

- Review local account creation tests under `T1136.001`.
- Review scheduled task tests under `T1053.005`.
- Use tests that support cleanup.
- Confirm account and task artifacts are removed after testing.

Expected telemetry for local administrator creation:

- Event ID 4720 for account creation.
- Event ID 4732 for local Administrators group membership.
- Matching account SID between created account and group addition.
- Built-in Administrators group SID `S-1-5-32-544`.

Expected telemetry for scheduled task creation:

- Event ID 4698.
- Task name.
- Task content.
- Creating user.
- PowerShell, script interpreter, LOLBin, encoded argument, or user-writable path in task content.

Validation evidence to capture:

- Account creation event.
- Group membership event.
- Scheduled task creation event.
- Detection output.
- Cleanup commands and result.

MVP status:

- Local administrator creation is a strong second validation target.
- Scheduled task creation is useful but may require more tuning because legitimate software often creates tasks.

## Brute Force Simulations

Mapped detections:

- [Windows Brute Force](detections/windows_brute_force.md)
- [Successful Login After Multiple Failures](detections/successful_login_after_multiple_failures.md)

Simulation goals:

- Generate repeated failed network or RDP logons for one test account.
- Generate a successful logon after multiple failures.

Atomic Red Team strategy:

- Use Atomic Red Team only if the selected test safely generates Windows authentication telemetry in a lab.
- Prefer controlled local lab procedures if Atomic coverage is not a clean fit.
- Avoid testing against any real remote service or production account.

Expected telemetry:

- Event ID 4625 for failed logons.
- Event ID 4624 for successful logon after failures.
- LogonType 3 or 10.
- Same `TargetUserName`, `TargetDomainName`, and `IpAddress`.
- Events within the configured detection window.

Validation risks:

- Source IP may be missing, loopback, NATed, or recorded differently depending on test method.
- Local console failures may not match LogonType 3 or 10.
- RDP testing requires careful lab isolation.
- Account lockout policy can interrupt testing.

Validation evidence to capture:

- Failure event count.
- Success event.
- Time window.
- Source IP behavior.
- Detection output.
- Any account lockout or policy side effects.

MVP status:

- Valuable, but not the first validation target. Correlation and source IP behavior make it harder than PowerShell or local admin tests.

## Detection-To-Test Mapping

| Detection | ATT&CK | Simulation Type | Candidate Validation Source | MVP Priority |
| --- | --- | --- | --- | --- |
| PowerShell encoded command | T1059.001 | PowerShell execution | Atomic Red Team PowerShell test or benign encoded command | 1 |
| New local administrator account | T1136.001 | Local account persistence | Atomic Red Team local account test or controlled `net user` lab test | 2 |
| Suspicious scheduled task creation | T1053.005 | Scheduled task persistence | Atomic Red Team scheduled task test or controlled `schtasks` lab test | 3 |
| Windows brute force | T1110.001 | Authentication failure pattern | Controlled Windows/RDP lab test | 4 |
| Successful login after multiple failures | T1110.001, T1078 | Authentication correlation | Controlled Windows/RDP lab test | 5 |

## MVP Roadmap

### Step 1: Prepare Lab Host

- Use an isolated Windows VM.
- Create synthetic local test users.
- Enable required Windows auditing.
- Confirm event collection location.
- Document host setup in `lab/testing/`.

### Step 2: Validate PowerShell Encoded Command

- Run a benign encoded command.
- Capture Event ID 4688 or Sysmon Event ID 1.
- Confirm command-line field is present.
- Run the detection query or rule where possible.
- Add validation notes.

### Step 3: Validate Local Administrator Creation

- Create a temporary local account.
- Add it to Administrators.
- Capture 4720 and 4732.
- Remove the account.
- Confirm SID correlation.
- Add validation notes.

### Step 4: Validate Scheduled Task Creation

- Create a benign scheduled task with suspicious-looking but harmless content.
- Capture 4698.
- Remove the task.
- Confirm task content field availability.
- Add false positive and tuning notes.

### Step 5: Validate Authentication Correlation

- Generate controlled failed logons.
- Generate a successful logon after failures.
- Capture source IP behavior.
- Test correlation in SPL or KQL.
- Document backend limitations.

## Future Roadmap

### Expand Atomic Coverage

- Add mapped Atomic technique references per detection.
- Track which tests are safe, noisy, or not useful.
- Maintain cleanup notes.

### Add Validation Metadata

- Create a small validation status file per detection.
- Track validation level, backend, data source, and evidence path.
- Use metadata to generate dashboard-ready status.

### Add Wazuh Collection

- Add Wazuh only after at least one Windows event source is understood.
- Confirm how Wazuh normalizes Event IDs and fields.
- Document Wazuh-specific field mappings.

### Add Grafana Views

- Build dashboards only after validation metadata exists.
- Show validation status, ATT&CK coverage, and evidence links.
- Avoid fake alert volume.

### Add CI Checks

- Validate sample JSON.
- Validate detection file coverage.
- Validate required Markdown sections.
- Add Sigma parsing once tooling is selected.

## Evidence Template

Use this when documenting an attack simulation result:

```text
Detection:
ATT&CK technique:
Simulation source: Atomic Red Team | manual lab test
Test name or ID:
Lab host:
Telemetry source:
Event IDs observed:
Expected trigger:
Actual result:
Detection backend:
Field mapping notes:
False positive observations:
Cleanup completed: yes | no
Evidence path:
Limitations:
```

## Guardrails

- Do not run Atomic tests outside an isolated lab.
- Do not test against systems you do not own or administer.
- Do not store real secrets or sensitive telemetry.
- Do not claim validation without evidence.
- Do not prioritize impressive dashboards before detection evidence.

## Strategic Recommendation

Start with PowerShell encoded command validation.

It is the fastest path to a credible first validation artifact because the telemetry is simple, the command can be benign, and the expected process creation fields are easy to inspect. After that, validate local administrator creation, then scheduled task creation, and leave brute force correlation for a later step when authentication telemetry collection is understood.
