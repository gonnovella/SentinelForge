# Portfolio Integration Pack

## Purpose

This document provides portfolio-ready copy and guidance for presenting SentinelForge on a personal website, GitHub profile, CV, or recruiter-facing project page.

The positioning should stay accurate: SentinelForge is an MVP Blue Team Detection Engineering Lab foundation with documented draft detections, synthetic sample telemetry, Python validation utilities, and a roadmap toward controlled validation.

## Portfolio Section Copy

### Short Version

**SentinelForge** is an open-source Blue Team Detection Engineering Lab focused on documented Windows detections, Sigma rules, Splunk SPL, Microsoft Sentinel KQL, MITRE ATT&CK mapping, synthetic sample telemetry, and practical validation workflows.

### Standard Version

**SentinelForge** is a cybersecurity portfolio project built to demonstrate practical Detection Engineering and Security Engineering skills. The project shows how detections are structured from objective to telemetry requirements, Sigma logic, SIEM query translation, MITRE ATT&CK mapping, false positive analysis, tuning notes, testing plans, and limitations.

The current MVP includes five draft Windows-focused detections, matching Sigma/Splunk/Sentinel files, synthetic sample logs, Python validation utilities, GitHub project hygiene, and a clear roadmap toward controlled lab validation.

### Detailed Version

**SentinelForge** is an open-source Blue Team Detection Engineering Lab designed to make detection reasoning visible. Instead of presenting isolated queries, each detection is treated as an engineering artifact with required telemetry, detection logic, platform-specific translations, MITRE ATT&CK mapping, false positives, tuning guidance, expected result, test procedure, and limitations.

The project currently demonstrates a documentation-first detection workflow across Sigma, Splunk SPL, and Microsoft Sentinel KQL. It also includes synthetic Windows event samples, Python utilities for repository validation, a minimal Docker lab foundation, a Translation Engine MVP design, and a Windows brute force case study.

SentinelForge is not presented as production-ready. The next major milestone is controlled validation evidence for one detection end to end.

## Featured Project Summary

Recommended featured project card:

```text
SentinelForge
Blue Team Detection Engineering Lab

Open-source cybersecurity portfolio project focused on Sigma-first detections, Splunk SPL and Sentinel KQL translation, MITRE ATT&CK mapping, synthetic telemetry, Python validation utilities, and a realistic roadmap toward controlled lab validation.

Status: MVP lab foundation. Detections are draft/test content until controlled validation evidence exists.
```

Recommended project metadata:

```text
Role: Creator / Detection Engineering Lab Author
Focus: Blue Team, Detection Engineering, SIEM Translation, MITRE ATT&CK
Technologies: Sigma, Splunk SPL, Microsoft Sentinel KQL, Python, Docker, GitHub Actions, Markdown
Repository: add final GitHub URL
Release: v0.1.0 - Initial Detection Engineering MVP
```

## Technical Highlights

Use these highlights in a portfolio project page:

- Authored five draft Windows-focused detections covering brute force activity, successful login after failures, encoded PowerShell, local administrator creation, and suspicious scheduled task creation.
- Created matching Sigma, Splunk SPL, and Microsoft Sentinel KQL content for each detection.
- Documented detection objectives, telemetry requirements, logic, MITRE ATT&CK mappings, false positives, tuning notes, test procedures, expected results, and limitations.
- Added synthetic Windows event samples for early review and parser testing.
- Built Python utilities for detection file coverage validation and detection index generation.
- Added GitHub Actions workflow for current validation checks.
- Created a validation framework with clear maturity levels from draft detection to controlled lab validation.
- Wrote a technical case study for Windows brute force detection.
- Designed a Translation Engine MVP for future Sigma-to-SIEM translation support.
- Added open-source project hygiene: license, contribution guide, security policy, changelog, issue templates, pull request template, and release notes.

Do not describe these as validated production detections until backend or lab evidence exists.

## Recruiter-Friendly Value

SentinelForge helps recruiters quickly understand that the creator can:

- Choose a focused cybersecurity project theme.
- Structure technical work professionally.
- Explain detection logic in clear English.
- Work with common Blue Team formats and concepts.
- Use MITRE ATT&CK responsibly.
- Document false positives, tuning, and limitations.
- Build small Python utilities that support project quality.
- Separate completed work from planned work.

Recruiter-facing summary:

> SentinelForge shows practical Blue Team thinking: documented detections, explicit telemetry assumptions, SIEM translation awareness, MITRE ATT&CK mapping, synthetic sample data, Python validation utilities, and honest validation planning.

Best audience fit:

- Junior SOC Analyst roles.
- Detection Engineering trainee roles.
- Security Engineer roles with Blue Team focus.
- Cybersecurity apprenticeship or internship applications.
- Portfolio review for technical recruiters.

## Visual Recommendations

Use visuals that prove actual repository work.

### Priority 1: README Overview

Show:

- Project title.
- Current status.
- Detection coverage table.
- Limitations.

Purpose:

- Fast recruiter first impression.

### Priority 2: Detection Index

Show:

- Five detections.
- Sigma, Splunk SPL, and Sentinel KQL coverage.
- MITRE mappings.

Purpose:

- Demonstrates project structure and consistency.

### Priority 3: Windows Brute Force Case Study

Show:

- Problem.
- Telemetry.
- Sigma/SPL/KQL translation sections.
- Validation limitations.

Purpose:

- Demonstrates detection engineering reasoning.

### Priority 4: Validation Command Output

Show:

```powershell
python scripts/validate_rules.py
```

Purpose:

- Shows simple automation and quality control.

### Priority 5: Synthetic Sample Log

Show:

- One small excerpt from a synthetic sample log.
- The related detection documentation.

Purpose:

- Shows telemetry awareness without using sensitive data.

Avoid:

- Fake SOC dashboards.
- Fake alert volume.
- Wazuh or Grafana screenshots before deployment.
- MITRE heatmaps that imply broad coverage from five detections.
- Any visual that implies live validation before evidence exists.

## Portfolio Page Layout

Recommended layout:

1. Project title and one-line summary.
2. Current status badge or short status line.
3. Problem statement.
4. What the project demonstrates.
5. Technical highlights.
6. Detection coverage snapshot.
7. Case study link.
8. Validation status and limitations.
9. Screenshots or GIFs based on real repo output.
10. CTA buttons.

Suggested status line:

```text
Status: MVP lab foundation with draft detections, synthetic sample telemetry, basic validation utilities, and controlled validation planned.
```

## CTA

Use two or three clear calls to action.

### Primary CTA

```text
View the SentinelForge GitHub repository
```

### Secondary CTA

```text
Read the Windows Brute Force case study
```

### Technical CTA

```text
Review the detection coverage index
```

### Recruiter CTA

```text
See how SentinelForge maps to Detection Engineering skills
```

Recommended links:

- GitHub repository URL after publication.
- [Demo Path](demo-path.md)
- [Detection Index](detection-index.md)
- [Windows Brute Force Case Study](case-studies/windows-brute-force.md)
- [CV Impact](cv-impact.md)

## Copy Guardrails

Use:

- "MVP lab foundation."
- "Draft detections with documented assumptions."
- "Synthetic sample telemetry."
- "Validation workflow in progress."
- "Controlled validation planned."
- "Defensive and educational use only."

Avoid:

- "Production-ready SOC platform."
- "Fully validated detection library."
- "Live SIEM-tested detections."
- "Wazuh/Grafana deployment complete."
- "Enterprise monitoring solution."

## Final Portfolio Positioning

SentinelForge should be presented as the flagship proof of direction: an emerging Detection Engineer / Security Engineer building practical, honest, well-documented Blue Team work.

The strongest message is not that the project is finished. The strongest message is that the creator understands how real detection engineering moves from idea, to telemetry, to logic, to translation, to testing, to validation evidence.
