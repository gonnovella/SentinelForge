# SentinelForge

![Status](https://img.shields.io/badge/status-MVP%20lab%20foundation-blue)
![Use](https://img.shields.io/badge/use-defensive%20security-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Detections](https://img.shields.io/badge/detections-5-lightgrey)
![Platforms](https://img.shields.io/badge/platforms-Sigma%20%7C%20Splunk%20%7C%20Sentinel-informational)
![License](https://img.shields.io/badge/license-MIT-green)

SentinelForge is an open-source Blue Team Detection Engineering Lab built as a realistic cybersecurity portfolio project.

It focuses on practical detection engineering work: documenting detection logic, mapping behavior to MITRE ATT&CK, maintaining Sigma rules, translating detections to Splunk SPL and Microsoft Sentinel KQL, and preparing a small local lab for future validation.

## Current Status

SentinelForge is currently an MVP lab foundation. It includes documented draft detections, SIEM query translations, synthetic sample telemetry, basic validation utilities, GitHub project hygiene, and a clear validation roadmap.

It does not yet include lab-validated detections, live SIEM execution evidence, deployed Wazuh/Grafana services, or production-ready controls.

## Why This Project Exists

Many security portfolios show tools without explaining detection decisions. SentinelForge is designed to show the engineering process behind detections:

- What behavior is being detected.
- What telemetry is required.
- How the rule or query works.
- Which MITRE ATT&CK technique is relevant.
- What false positives and limitations exist.
- How the detection can be tested and improved.

The goal is not to present a production SOC platform. The goal is to build a clear, reviewable, recruiter-friendly Blue Team project that demonstrates practical judgment.

## Architecture Summary

SentinelForge is organized around four areas:

- Detection content: Sigma rules, Splunk SPL, Microsoft Sentinel KQL, and Markdown writeups.
- Methodology: documentation standards, detection lifecycle, limitations, and tuning guidance.
- Automation: Python utilities for coverage validation and detection index generation.
- Local lab foundation: Docker Compose smoke test, synthetic sample logs, and planned Wazuh/Grafana integration.

Current architecture documentation:

- [Architecture](docs/architecture.md)
- [Detection Methodology](docs/detection-methodology.md)
- [Project State](PROJECT_STATE.md)

## Current Capabilities

- Five draft Windows-focused detections.
- Sigma, Splunk SPL, and Microsoft Sentinel KQL coverage for each detection.
- Markdown documentation for each detection, including telemetry, logic, MITRE mapping, false positives, tuning notes, test procedure, expected result, and limitations.
- Synthetic sample logs for early review and parser testing.
- Python utility to validate detection file coverage.
- Python utility to generate the detection index.
- Translation Engine MVP design scaffold for future Sigma-to-SIEM translation work.
- First technical case study for Windows brute force detection.
- Minimal Docker Compose lab foundation.
- Wazuh and Grafana planning documentation.
- GitHub issue templates, pull request template, and basic validation workflow.

## Detection Coverage

| Detection | Sigma | Splunk SPL | Sentinel KQL | MITRE Technique | Documentation |
| --- | --- | --- | --- | --- | --- |
| Windows Brute Force Against Single Account | Yes | Yes | Yes | T1110.001 - Brute Force: Password Guessing | [docs](docs/detections/windows_brute_force.md) |
| Successful Windows Login After Multiple Failures | Yes | Yes | Yes | T1110.001 - Brute Force: Password Guessing<br>T1078 - Valid Accounts | [docs](docs/detections/successful_login_after_multiple_failures.md) |
| PowerShell Encoded Command Execution | Yes | Yes | Yes | T1059.001 - Command and Scripting Interpreter: PowerShell | [docs](docs/detections/powershell_encoded_command.md) |
| New Local Administrator Account | Yes | Yes | Yes | T1136.001 - Create Account: Local Account | [docs](docs/detections/new_local_administrator_account.md) |
| Suspicious Scheduled Task Creation | Yes | Yes | Yes | T1053.005 - Scheduled Task/Job: Scheduled Task | [docs](docs/detections/suspicious_scheduled_task_creation.md) |

Generated index:

- [Detection Index](docs/detection-index.md)

## Quick Start

Prerequisites:

- Docker Desktop
- Git
- Python 3.11+

Clone the repository:

```powershell
git clone <repository-url>
cd SentinelForge
```

Validate detection file coverage:

```powershell
python scripts/validate_rules.py
```

Regenerate the detection index:

```powershell
python scripts/generate_detection_index.py
```

Parse the synthetic sample logs:

```powershell
python -m json.tool lab/sample-logs/windows_bruteforce_sample.json
python -m json.tool lab/sample-logs/powershell_encoded_command_sample.json
python -m json.tool lab/sample-logs/local_admin_creation_sample.json
python -m json.tool lab/sample-logs/scheduled_task_creation_sample.json
```

Run the minimal Docker lab foundation check:

```powershell
docker compose -f lab/docker-compose.yml up --remove-orphans
docker compose -f lab/docker-compose.yml down
```

## Repository Structure

```text
.github/                 GitHub templates and validation workflow
docs/                    Project documentation and detection writeups
docs/case-studies/       Technical detection case studies
detections/sigma/        Sigma detection rules
detections/splunk/       Splunk SPL translations
detections/sentinel-kql/ Microsoft Sentinel KQL translations
detections/elastic/      Planned Elastic-compatible target notes
lab/                     Docker lab foundation and sample logs
scripts/                 Python helper utilities
```

Key documents:

- [Roadmap](docs/roadmap.md)
- [Demo Path](docs/demo-path.md)
- [Validation Framework](docs/validation-framework.md)
- [Testing Playbooks](docs/testing-playbooks.md)
- [Translation Engine MVP](docs/translation-engine.md)
- [Windows Brute Force Case Study](docs/case-studies/windows-brute-force.md)
- [CV Impact](docs/cv-impact.md)
- [Scripts](scripts/README.md)
- [Local Lab](lab/README.md)
- [Sample Logs](lab/sample-logs/README.md)
- [Wazuh Lab Notes](lab/wazuh/README.md)
- [Grafana Lab Notes](lab/grafana/README.md)

Open-source project files:

- [License](LICENSE)
- [Contributing](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [v0.1.0 Release Notes](docs/releases/v0.1.0.md)

## Roadmap

Current focus:

- Validate the first detection pack against controlled telemetry.
- Extend validation beyond file coverage checks.
- Add Sigma parsing and Markdown section checks.
- Use synthetic sample logs as the first validation input.

Planned work:

- Add controlled lab-captured Windows telemetry.
- Introduce Wazuh only when there is a clear ingestion and validation use case.
- Add Grafana dashboards after meaningful telemetry or validation metrics exist.
- Add Sigma-to-SPL and Sigma-to-KQL conversion helpers.
- Expand detection coverage while keeping each rule documented and testable.

## Limitations

- Detections are draft/test content and are not lab-validated yet.
- Synthetic sample logs are not production evidence.
- The Docker lab is a foundation smoke test only.
- Wazuh and Grafana are not deployed.
- SPL and KQL translations have not been verified against live SIEM data.
- Python validation currently checks file coverage only.
- Telemetry fields must be reviewed against real data sources before detections are marked complete.

## CV / Portfolio Value

SentinelForge is intended to demonstrate:

- Detection engineering methodology.
- MITRE ATT&CK mapping.
- Sigma rule authoring.
- SIEM translation awareness across Splunk SPL and Microsoft Sentinel KQL.
- SOC-focused documentation, false positive analysis, and tuning notes.
- Practical Python automation for project quality checks.
- A realistic approach to lab planning without overstating maturity.

Suggested positioning:

> Building SentinelForge, an open-source Blue Team Detection Engineering Lab focused on documented Sigma detections, SIEM query translation, MITRE ATT&CK mapping, synthetic sample telemetry, and repeatable validation workflows.

## Disclaimer

SentinelForge is for educational and defensive security use only.

The detections, sample logs, and lab notes are intended for learning, portfolio development, and Blue Team practice. They are not production-ready controls and should be reviewed, tested, and tuned before use in any real environment.
