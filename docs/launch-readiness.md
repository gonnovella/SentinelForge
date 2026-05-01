# SentinelForge v0.1.0 Launch Readiness

## Purpose

This document prepares SentinelForge for a public `v0.1.0` launch as a serious cybersecurity portfolio asset.

The launch position is conservative:

- SentinelForge is an Initial Detection Engineering MVP.
- Detections are draft/test content.
- Synthetic logs are for review and parser testing.
- SPL and KQL have not been verified against live SIEM data.
- Wazuh and Grafana are planned, not deployed.
- The project is for educational and defensive use only.

## Final Release Checklist

Complete these checks before tagging `v0.1.0`.

### Repository Content

- [ ] README has a clear current-status section.
- [ ] README limitations are visible and accurate.
- [ ] Detection coverage table lists only implemented formats.
- [ ] `PROJECT_STATE.md` reflects the current repository state.
- [ ] `CHANGELOG.md` includes the v0.1.0 scope.
- [ ] `LICENSE`, `CONTRIBUTING.md`, and `SECURITY.md` are present.
- [ ] `.github/` issue templates and pull request template are present.
- [ ] GitHub Actions validation workflow is present.
- [ ] No empty placeholder files are included.
- [ ] Planned features are labeled as planned.

### Detection Content

- [ ] Each detection has a Sigma rule.
- [ ] Each detection has a Splunk SPL file.
- [ ] Each detection has a Microsoft Sentinel KQL file.
- [ ] Each detection has Markdown documentation.
- [ ] Each detection document includes false positives, tuning notes, test procedure, expected result, and limitations.
- [ ] MITRE ATT&CK mappings are justified and not inflated.
- [ ] Elastic is described as planned only.

### Validation Checks

Run:

```powershell
python scripts/validate_rules.py
python scripts/generate_detection_index.py
```

Confirm:

- [ ] Detection coverage validation passes.
- [ ] `docs/detection-index.md` is current.
- [ ] Generated index changes are intentional.

Validate sample logs:

```powershell
python -m json.tool lab/sample-logs/windows_bruteforce_sample.json
python -m json.tool lab/sample-logs/powershell_encoded_command_sample.json
python -m json.tool lab/sample-logs/local_admin_creation_sample.json
python -m json.tool lab/sample-logs/scheduled_task_creation_sample.json
```

Confirm:

- [ ] All sample logs parse.
- [ ] Sample logs are clearly synthetic.
- [ ] No real usernames, domains, IP inventories, hostnames, or company names are present.

Optional Docker check:

```powershell
docker compose -f lab/docker-compose.yml up --remove-orphans
docker compose -f lab/docker-compose.yml down
```

Confirm:

- [ ] Docker check runs if Docker Desktop is available.
- [ ] The lab is described as a foundation check only.

### Claim Review

Search for and remove unsupported claims:

- [ ] Production-ready.
- [ ] Fully validated.
- [ ] Live SOC platform.
- [ ] Wazuh or Grafana deployed.
- [ ] Elastic detection coverage implemented.
- [ ] SPL or KQL verified in live SIEMs.

Allowed wording:

- MVP lab foundation.
- Draft detections with documented assumptions.
- Synthetic sample telemetry.
- Basic repository validation.
- Controlled validation planned.
- Defensive and educational use only.

## Launch Checklist

Use this checklist when publishing the repository.

### GitHub Repository Settings

- [ ] Repository name is `SentinelForge`.
- [ ] Repository description is concise:

```text
Blue Team Detection Engineering Lab with Sigma rules, Splunk SPL, Sentinel KQL, MITRE ATT&CK mapping, sample telemetry, and Python validation utilities.
```

- [ ] Repository is public.
- [ ] README renders correctly.
- [ ] License is detected by GitHub.
- [ ] GitHub Actions workflow appears under Actions.
- [ ] Issues are enabled.
- [ ] Discussions are optional and can remain disabled for v0.1.0.

### Recommended Topics

Add current topics:

- `detection-engineering`
- `blue-team`
- `cybersecurity`
- `soc`
- `sigma`
- `sigma-rules`
- `splunk`
- `splunk-spl`
- `microsoft-sentinel`
- `kql`
- `mitre-attack`
- `windows-security`
- `threat-detection`
- `security-automation`
- `python`

Do not add `wazuh`, `grafana`, `elastic-security`, or `atomic-red-team` until working evidence exists.

### First Public Checks

- [ ] Open the README in GitHub and check formatting.
- [ ] Open the detection coverage table.
- [ ] Open `docs/demo-path.md`.
- [ ] Open `docs/case-studies/windows-brute-force.md`.
- [ ] Open `docs/releases/v0.1.0.md`.
- [ ] Confirm GitHub Actions passes after the first push.
- [ ] Create a `v0.1.0` tag only after the public repository renders correctly.

### Suggested Tag Command

Run only after the repository is ready:

```powershell
git tag -a v0.1.0 -m "Initial Detection Engineering MVP"
git push origin v0.1.0
```

## GitHub Release Page Draft

### Release Tag

```text
v0.1.0
```

### Release Title

```text
SentinelForge v0.1.0 - Initial Detection Engineering MVP
```

### Release Body

```markdown
## Summary

SentinelForge v0.1.0 is the first public MVP release of an open-source Blue Team Detection Engineering Lab.

This release establishes the project foundation: documented Windows detections, Sigma rules, Splunk SPL and Microsoft Sentinel KQL translations, MITRE ATT&CK mapping, synthetic sample telemetry, Python validation utilities, GitHub project hygiene, and a realistic roadmap toward controlled validation.

## Included

- 5 draft Windows-focused detections.
- Sigma, Splunk SPL, and Microsoft Sentinel KQL coverage for each detection.
- Detection documentation with telemetry requirements, detection logic, MITRE ATT&CK mapping, false positives, tuning notes, test procedures, expected results, and limitations.
- Generated detection index.
- Synthetic sample logs for early review and parser testing.
- Python utilities for detection coverage validation and index generation.
- Minimal Docker lab foundation.
- Translation Engine MVP design scaffold.
- Windows brute force technical case study.
- GitHub issue templates, pull request template, and basic validation workflow.
- MIT License, contribution guide, security policy, and changelog.

## Validation Status

Current validation:

- Detection file coverage validation passes.
- Synthetic JSON sample logs parse successfully.
- Basic GitHub Actions validation workflow is defined.

Not yet validated:

- Sigma YAML parsing with Sigma tooling.
- SPL execution in Splunk.
- KQL execution in Microsoft Sentinel.
- Detection behavior against lab-captured or live telemetry.
- Wazuh or Grafana workflows.

## Important Limitations

- Detections are draft/test content.
- Synthetic sample logs are not production or lab-captured evidence.
- SIEM query translations are not yet verified in live backends.
- Wazuh and Grafana are planned but not deployed.
- This project is for educational and defensive security use only.

## Next Milestone

v0.2.0 should focus on validation quality:

- Required Markdown section validation.
- Sigma YAML parsing or documented Sigma validation tooling.
- Sample-log field validation.
- First controlled telemetry validation note.
```

## LinkedIn Launch Checklist

### Before Posting

- [ ] Repository is public.
- [ ] README renders correctly.
- [ ] GitHub Actions check has run.
- [ ] `v0.1.0` release page is published.
- [ ] Final GitHub repository URL is added to launch copy.
- [ ] The post says detections are draft/test content.
- [ ] The post does not claim production readiness.
- [ ] The post does not claim live SIEM validation.
- [ ] Any screenshot used is based on real repository files or command output.

### Recommended Launch Assets

Use:

- `docs/linkedin-launch.md`
- `docs/demo-path.md`
- `docs/founder-brand.md`
- `docs/github-profile-strategy.md`

Suggested first screenshot set:

- README first screen.
- Detection coverage table.
- Detection index.
- Windows brute force case study.
- `python scripts/validate_rules.py` output.

### LinkedIn Post Positioning

Lead with:

- Practical Blue Team detection engineering.
- Documented detection reasoning.
- Sigma, Splunk SPL, Sentinel KQL, and MITRE ATT&CK.
- Honest validation roadmap.

Avoid leading with:

- Dashboards.
- Tool screenshots without evidence.
- Claims of operational SOC readiness.
- Wazuh/Grafana deployment claims.

### Suggested Hashtags

```text
#CyberSecurity #BlueTeam #DetectionEngineering #SOC #MITREATTACK #Sigma #Splunk #MicrosoftSentinel
```

## CV Integration Checklist

### CV Project Section

Add a project entry:

```text
SentinelForge - Blue Team Detection Engineering Lab
Open-source cybersecurity portfolio project focused on documented detections, SIEM query translation, MITRE ATT&CK mapping, synthetic telemetry, and validation planning.
```

### CV Bullet

Use:

```text
Built SentinelForge, an open-source Blue Team detection engineering lab with documented Windows detections, Sigma rules, Splunk SPL and Microsoft Sentinel KQL translations, MITRE ATT&CK mapping, synthetic sample telemetry, Python validation utilities, and a roadmap toward controlled lab validation.
```

### Skills To List

Use only skills visible in the repository:

- Detection Engineering
- Blue Team Security
- Sigma
- Splunk SPL
- Microsoft Sentinel KQL
- MITRE ATT&CK
- Windows Security Events
- Python
- Docker
- GitHub Actions
- Technical Documentation

### Interview Talking Point

Use:

```text
SentinelForge shows how I approach detection engineering: I define the behavior, document the telemetry, write Sigma-first logic, translate it to SPL and KQL, map it to MITRE ATT&CK, document false positives and tuning, and then plan validation before claiming the detection is proven.
```

### CV Guardrails

Do not write:

- Production SOC platform.
- Fully validated detection library.
- Live Wazuh/Grafana lab.
- Enterprise monitoring deployment.
- Proven Splunk and Sentinel detections.

Better wording:

- Detection engineering lab foundation.
- Draft detections with documented assumptions.
- Synthetic sample telemetry.
- Validation workflow in progress.
- Controlled lab validation planned.

## Final Launch Decision

Launch `v0.1.0` when:

- Local validation checks pass.
- Sample JSON files parse.
- README and release notes are accurate.
- GitHub Actions passes on the public repository.
- The release copy clearly states limitations.
- CV and LinkedIn wording remain honest.

Do not delay the MVP launch for dashboards, Wazuh, Grafana, Elastic output, or new detections. The strongest next improvement after launch is one controlled validation evidence path.
