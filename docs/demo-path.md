# SentinelForge Demo Path

## Purpose

This document gives different reviewers a practical path through SentinelForge.

The goal is to make the project easy to review, use, and test without overstating its maturity. SentinelForge is currently an MVP detection engineering lab foundation with documented draft detections, synthetic sample logs, and basic validation utilities. It is not a production SOC platform.

## Who This Project Is For

### Recruiters

Recruiters can use SentinelForge to understand the author's cybersecurity focus, documentation discipline, and ability to organize technical work.

Best signals:

- Clear Blue Team project scope.
- Detection coverage table.
- MITRE ATT&CK mapping.
- Professional README and governance files.
- Honest limitations.
- Case study showing detection engineering thinking.

### SOC Analysts

SOC analysts can use SentinelForge as a reference for how detections are structured, documented, translated, and tuned.

Best signals:

- Required telemetry is explicit.
- False positives and tuning notes are included.
- SPL and KQL translations preserve the detection intent.
- Validation status is separated from detection coverage.

### Blue Team Learners

Learners can use SentinelForge as a guided lab foundation for practicing detection writing and review.

Best signals:

- Sigma-first detection examples.
- Matching Splunk SPL and Sentinel KQL.
- Synthetic Windows event samples.
- Testing playbooks.
- Validation levels that explain what proof is still missing.

### Detection Engineers

Detection engineers can review SentinelForge for field assumptions, rule portability, correlation limits, and validation gaps.

Best signals:

- Detection docs include limitations.
- Translation Engine design calls out field compatibility constraints.
- Senior audit identifies weaknesses directly.
- No detection is claimed as lab-validated yet.

## How A Recruiter Should Review It

Recommended 5-minute path:

1. Start with the [README](../README.md).
2. Review the current status and limitations near the top.
3. Scan the detection coverage table.
4. Open the [Detection Index](detection-index.md).
5. Read the [Windows Brute Force case study](case-studies/windows-brute-force.md).
6. Check the [CV Impact](cv-impact.md) page.

What to look for:

- The project has a clear cybersecurity theme.
- The work is organized and readable.
- The author understands detection context, not just query syntax.
- Limitations are visible instead of hidden.

What not to assume:

- The detections are not production-ready.
- The queries have not been verified against live Splunk or Sentinel data.
- Wazuh and Grafana are planned, not deployed.

## How A SOC Analyst Should Use It

Recommended review path:

1. Open the [Detection Index](detection-index.md).
2. Pick one detection, such as [Windows Brute Force](detections/windows_brute_force.md).
3. Review the required telemetry and detection logic.
4. Compare the Sigma, Splunk SPL, and Sentinel KQL files for the same detection.
5. Check false positives, tuning notes, and limitations.
6. Review the related test scenario in [Testing Playbooks](testing-playbooks.md).

SOC analyst questions to ask:

- Does the required telemetry exist in my environment?
- Are the fields named the same in my SIEM?
- Is the threshold reasonable for my authentication volume?
- What benign activity could trigger this detection?
- What context would I need before escalating an alert?

Current practical use:

- Treat the detections as reviewable draft logic.
- Use the docs as a model for detection writeups.
- Adapt field names and thresholds before any operational use.

## How A Blue Team Learner Should Test It

Recommended hands-on path:

1. Install prerequisites:
   - Git
   - Python 3.11+
   - Docker Desktop if testing the lab foundation
2. Clone the repository.
3. Run detection file coverage validation:

```powershell
python scripts/validate_rules.py
```

4. Regenerate the detection index:

```powershell
python scripts/generate_detection_index.py
```

5. Parse the synthetic sample logs:

```powershell
python -m json.tool lab/sample-logs/windows_bruteforce_sample.json
python -m json.tool lab/sample-logs/powershell_encoded_command_sample.json
python -m json.tool lab/sample-logs/local_admin_creation_sample.json
python -m json.tool lab/sample-logs/scheduled_task_creation_sample.json
```

6. Read one detection end to end:
   - Detection doc.
   - Sigma rule.
   - Splunk SPL query.
   - Sentinel KQL query.
   - Sample log.
   - Testing playbook.

Recommended first detection:

- Windows brute force, because it has a case study and a synthetic sample that demonstrates the expected event shape.

## How To Validate Detections

SentinelForge uses validation levels from the [Validation Framework](validation-framework.md):

| Level | Meaning |
| --- | --- |
| L0 | Draft detection logic and documentation exist. |
| L1 | Repository coverage checks pass. |
| L2 | Synthetic sample logs have been reviewed. |
| L3 | Sigma/SPL/KQL has been parsed or executed in a relevant tool. |
| L4 | Controlled lab telemetry triggers the detection as expected. |
| L5 | Detection is tuned for a specific environment. |

Current status:

- Initial detections are at L1.
- Synthetic samples are available for L2 review.
- No detection should be described as L3, L4, or L5 yet.

Practical validation sequence:

1. Confirm required files exist with `scripts/validate_rules.py`.
2. Confirm sample JSON parses.
3. Check that sample logs contain the fields required by the detection.
4. Parse or run the query in the target backend.
5. Generate controlled lab telemetry.
6. Compare expected and actual results.
7. Document evidence and limitations.
8. Update the validation status only after proof exists.

Minimum evidence for a strong validation note:

- Detection name.
- Validation level.
- Data source.
- Test steps.
- Expected result.
- Actual result.
- Backend or parser used.
- Field mapping changes.
- False positive notes.
- Limitations.

## MVP Hands-On Path

This is the recommended path for the current MVP state.

### Step 1: Repository Orientation

Read:

- [README](../README.md)
- [Architecture](architecture.md)
- [Project State](../PROJECT_STATE.md)

Goal:

- Understand what is implemented, planned, and explicitly not claimed.

### Step 2: Detection Coverage Review

Run:

```powershell
python scripts/validate_rules.py
python scripts/generate_detection_index.py
```

Read:

- [Detection Index](detection-index.md)
- [Detection Writeups](detections/README.md)

Goal:

- Confirm each detection has Sigma, Splunk SPL, Sentinel KQL, and documentation coverage.

### Step 3: One Detection Deep Dive

Read:

- [Windows Brute Force case study](case-studies/windows-brute-force.md)
- [Windows Brute Force detection doc](detections/windows_brute_force.md)
- [Windows Brute Force Sigma rule](../detections/sigma/windows_brute_force.yml)
- [Windows Brute Force SPL](../detections/splunk/windows_brute_force.spl)
- [Windows Brute Force KQL](../detections/sentinel-kql/windows_brute_force.kql)

Goal:

- Understand how one detection moves from objective to rule, query translation, tuning, and validation planning.

### Step 4: Synthetic Sample Review

Open:

- [Windows brute force sample log](../lab/sample-logs/windows_bruteforce_sample.json)
- [Sample Logs README](../lab/sample-logs/README.md)

Goal:

- Check that the sample event shape matches the fields assumed by the detection.

### Step 5: Validation Planning

Read:

- [Validation Framework](validation-framework.md)
- [Testing Playbooks](testing-playbooks.md)
- [Attack Simulation Roadmap](attack-simulation-roadmap.md)

Goal:

- Understand what must happen before any detection can be called validated.

## Future Premium Path

The future path should focus on proof before polish.

### Phase 1: Stronger Local Validation

Add:

- Required Markdown section validation.
- Sigma YAML parsing.
- Sample-log field validation.
- First controlled lab validation note.

Outcome:

- The project moves from file coverage to evidence-based validation.

### Phase 2: One Fully Demonstrated Detection

Add:

- Controlled telemetry generation steps.
- Captured event evidence.
- Query execution result.
- Field mapping notes.
- Updated detection writeup.

Recommended first target:

- PowerShell encoded command or Windows brute force.

Outcome:

- Recruiters see a complete story.
- SOC analysts see technical realism.
- Detection engineers see proof, not just documentation.

### Phase 3: SIEM-Specific Evidence

Add:

- Splunk parser/query result for one detection.
- Sentinel KQL result for one detection.
- Documented schema differences.

Outcome:

- The project becomes more credible as cross-platform detection engineering work.

### Phase 4: Lab Dashboard Evidence

Add only after validation data exists:

- Wazuh ingestion evidence.
- Grafana validation dashboard.
- Detection status overview.
- MITRE coverage visual with validation status.

Outcome:

- Visual polish is backed by real data rather than invented alert volume.

## Best First Demo

For the current repository, the strongest live demo is:

1. Show the README status and detection coverage table.
2. Run `python scripts/validate_rules.py`.
3. Open the Detection Index.
4. Walk through the Windows Brute Force case study.
5. Show the synthetic sample log.
6. Explain the next validation step.

This demo is honest, fast, and aligned with the project's actual maturity.

## What This Demo Should Not Claim

Do not claim:

- Production readiness.
- Validated detections.
- Live SOC monitoring.
- Deployed Wazuh or Grafana.
- Tested Splunk or Sentinel execution.
- Complete Elastic support.

Better phrasing:

- MVP detection engineering lab foundation.
- Draft detections with documented assumptions.
- Synthetic sample telemetry for early review.
- Validation workflow in progress.
- Roadmap toward controlled lab evidence.
