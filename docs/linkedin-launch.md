# SentinelForge Launch Assets

## Purpose

This file contains launch copy for presenting SentinelForge on LinkedIn, in a CV, and during interviews.

The positioning is intentionally professional and conservative. SentinelForge should be presented as a Blue Team detection engineering portfolio project, not as a production SOC platform.

## Premium LinkedIn Launch Post

I have been building **SentinelForge**, an open-source Blue Team Detection Engineering Lab focused on practical detection work rather than tool screenshots.

The project is designed to show the full reasoning behind a detection:

- What behavior is being detected
- What telemetry is required
- How the detection logic works
- How it maps to MITRE ATT&CK
- What false positives may occur
- How the rule can be tuned
- What limitations still exist

Current scope:

- 5 draft Windows detections
- Sigma rules
- Splunk SPL translations
- Microsoft Sentinel KQL translations
- MITRE ATT&CK mapping
- Detection writeups with false positives and limitations
- Synthetic sample telemetry
- Python validation utilities
- Minimal Docker lab foundation
- Wazuh/Grafana roadmap for future validation work

The goal is not to claim production readiness. The goal is to build a realistic, reviewable portfolio project that demonstrates detection engineering thinking, documentation discipline, and a practical Blue Team workflow.

The current detections cover:

- Windows brute force
- Successful login after multiple failures
- PowerShell encoded command execution
- New local administrator account creation
- Suspicious scheduled task creation

What I am focusing on next:

- Better validation checks
- Sigma parsing
- Sample-log field validation
- Controlled lab evidence for one detection end to end

This project has been useful because it forces every detection to answer the questions an analyst or SOC manager would actually ask: What data do we need? Why does this logic work? What could be noisy? What is not proven yet?

Repository: add the final GitHub repository URL before publishing this post.

Feedback from detection engineers, SOC analysts, and Blue Team practitioners is welcome.

Suggested hashtags:

`#CyberSecurity` `#BlueTeam` `#DetectionEngineering` `#SOC` `#MITREATTACK` `#Sigma` `#Splunk` `#MicrosoftSentinel`

## Short LinkedIn Version

I built **SentinelForge**, an open-source Blue Team Detection Engineering Lab focused on documented detections, SIEM query translation, MITRE ATT&CK mapping, and validation planning.

Current scope:

- 5 draft Windows detections
- Sigma, Splunk SPL, and Microsoft Sentinel KQL
- Detection writeups with telemetry requirements, false positives, tuning notes, test procedures, and limitations
- Synthetic sample logs
- Python validation utilities
- Minimal Docker lab foundation

This is not a production SOC platform. It is a realistic portfolio project designed to show detection engineering thinking clearly and honestly.

Repository: add the final GitHub repository URL before publishing this post.

## CV Bullet Point

- Built SentinelForge, an open-source Blue Team detection engineering lab with documented Windows detections, Sigma rules, Splunk SPL and Microsoft Sentinel KQL translations, MITRE ATT&CK mapping, synthetic sample telemetry, and Python validation utilities.

## Resume Project Section

**SentinelForge - Blue Team Detection Engineering Lab**

Open-source cybersecurity portfolio project focused on detection engineering methodology, SIEM query translation, and defensive lab validation.

Key work:

- Authored 5 draft Windows detections covering brute force activity, successful login after failures, encoded PowerShell, local administrator creation, and suspicious scheduled task creation.
- Created Sigma, Splunk SPL, and Microsoft Sentinel KQL versions for each detection.
- Documented telemetry requirements, detection logic, MITRE ATT&CK mapping, false positives, tuning notes, test procedures, expected results, and limitations.
- Added synthetic sample logs and Python utilities for detection coverage validation and index generation.
- Built a minimal Docker lab foundation with Wazuh and Grafana integration planned for future validation.

Technologies:

- Sigma
- Splunk SPL
- Microsoft Sentinel KQL
- MITRE ATT&CK
- Python
- Docker
- Windows Security event telemetry

Status:

- Detection pack and documentation foundation complete.
- Lab validation and live SIEM testing are planned next steps.

## Interview Explanation

SentinelForge is a Blue Team detection engineering project I built to demonstrate how I think through detections from idea to documentation.

Instead of only writing isolated queries, I built each detection with a consistent structure:

- Objective
- Required telemetry
- Detection logic
- Sigma rule
- Splunk SPL query
- Microsoft Sentinel KQL query
- MITRE ATT&CK mapping
- False positives
- Tuning notes
- Test procedure
- Expected result
- Limitations

The first detection pack focuses on common Windows SOC scenarios: brute force attempts, login success after failures, encoded PowerShell, local administrator creation, and scheduled task creation.

I also added Python utilities to check that every detection has complete file coverage and to generate a detection index. The lab currently includes synthetic sample logs and a minimal Docker foundation, while Wazuh and Grafana are documented as future validation components.

The important point is that I am not presenting this as production-ready. The current value is in the detection engineering process, documentation quality, explicit field assumptions, and validation roadmap. The next technical step is to validate one detection against controlled telemetry and document the evidence.

## "Why I Built This" Narrative

I built SentinelForge because many cybersecurity portfolio projects focus on tools but do not show the thinking behind detection work.

In a real SOC or detection engineering role, a useful detection is not just a query. It needs context:

- What behavior matters?
- What telemetry is required?
- Are the fields realistic?
- What benign activity could trigger it?
- How should an analyst tune it?
- How do we know it works?

SentinelForge is my attempt to make that process visible. Each detection is written as a small engineering artifact, with the rule/query and the operational explanation side by side.

I also wanted the project to stay honest. The detections are draft/test content until they are validated. The sample logs are synthetic. The Wazuh and Grafana work is planned, not claimed as complete. That honesty matters because detection engineering is only credible when the assumptions and limitations are clear.

## Recruiter-Friendly Positioning

Use this positioning when speaking to recruiters:

> SentinelForge is my open-source Blue Team portfolio project. It shows how I write and document detections across Sigma, Splunk SPL, and Microsoft Sentinel KQL, map them to MITRE ATT&CK, explain false positives and tuning, and prepare validation workflows using Python, Docker, and synthetic telemetry.

Key points to emphasize:

- Practical Blue Team project.
- Clear cybersecurity focus.
- Demonstrates documentation and engineering discipline.
- Shows familiarity with SIEM detection formats.
- Honest about limitations and validation status.
- Designed to be reviewed by recruiters, SOC managers, and detection engineers.

Avoid saying:

- "Production-ready SOC lab."
- "Fully validated detections."
- "Enterprise monitoring platform."
- "Wazuh/Grafana deployment is complete."

Better phrasing:

- "Detection engineering lab foundation."
- "Draft detections with documented assumptions."
- "Validation workflow in progress."
- "Synthetic sample telemetry for early review."
- "Future Wazuh/Grafana integration planned after validation data exists."

## One-Sentence Pitch

SentinelForge is an open-source Blue Team detection engineering lab that demonstrates documented Sigma, Splunk SPL, and Sentinel KQL detections with MITRE ATT&CK mapping, synthetic sample telemetry, Python validation utilities, and a realistic roadmap toward lab validation.

## 30-Second Pitch

SentinelForge is my Blue Team detection engineering portfolio project. I built it to show how I design, document, and organize detections across Sigma, Splunk SPL, and Microsoft Sentinel KQL. Each detection includes telemetry requirements, detection logic, MITRE ATT&CK mapping, false positives, tuning notes, test procedure, expected result, and limitations. It currently includes five draft Windows detections, synthetic sample logs, Python validation utilities, and a minimal Docker lab foundation. The next milestone is validating one detection end to end with controlled telemetry.
