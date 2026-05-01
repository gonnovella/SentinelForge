# Founder Brand

## Purpose

This document defines practical personal branding language for the creator of SentinelForge.

The goal is to position the creator as an emerging Detection Engineer / Security Engineer through evidence-based project work, not inflated claims.

## Personal Positioning Statement

I am building toward Detection Engineering and Security Engineering roles by creating practical Blue Team projects that show how detections are designed, documented, translated, and validated.

SentinelForge is my flagship portfolio project: an open-source detection engineering lab focused on Sigma rules, Splunk SPL, Microsoft Sentinel KQL, MITRE ATT&CK mapping, synthetic telemetry, Python validation utilities, and a realistic path toward controlled lab validation.

Short version:

> Emerging Detection Engineer / Security Engineer building practical Blue Team projects around documented detections, SIEM query translation, MITRE ATT&CK mapping, and validation workflows.

## Interview Talking Points

### Project Overview

- SentinelForge is a Blue Team Detection Engineering Lab.
- It is designed to show the full reasoning behind detections, not only isolated rules or queries.
- The first detection pack covers common Windows SOC scenarios.
- Each detection includes Sigma, Splunk SPL, Sentinel KQL, MITRE mapping, false positives, tuning notes, test procedure, expected result, and limitations.

### Technical Judgment

- I keep telemetry assumptions explicit because detections fail when fields do not exist or are parsed differently.
- I separate detection coverage from validation status.
- I avoid claiming production readiness without backend execution or controlled telemetry evidence.
- I document false positives and tuning because detections need analyst context to be useful.

### Current Limitations

- The current detections are draft/test content.
- Synthetic logs are used for early review and parser work.
- SPL and KQL have not yet been verified against live SIEM data.
- Wazuh and Grafana are planned future validation components, not deployed services.

### Next Technical Step

- Improve validation by adding required Markdown section checks, Sigma parsing, sample-log field validation, and one controlled lab validation note.

## Recruiter Narrative

SentinelForge shows that I am developing hands-on Blue Team engineering skills in a structured way.

It demonstrates:

- A clear cybersecurity focus.
- Familiarity with detection formats and SIEM query languages.
- Understanding of MITRE ATT&CK mapping.
- Practical documentation discipline.
- Python automation for repository quality checks.
- Awareness that security detections require validation, tuning, and limitations.

Recruiter-friendly summary:

> I am building SentinelForge to demonstrate practical Detection Engineering skills: writing documented Windows detections, translating logic across Sigma, Splunk SPL, and Sentinel KQL, mapping behavior to MITRE ATT&CK, and creating validation workflows that move detections from draft logic toward controlled evidence.

## Why I Built SentinelForge

I built SentinelForge because many cybersecurity portfolio projects show tools but do not show the thinking behind detection work.

In detection engineering, a useful detection needs more than a query. It needs:

- A clear objective.
- Realistic telemetry requirements.
- Field assumptions.
- Detection logic.
- MITRE ATT&CK context.
- False positive analysis.
- Tuning guidance.
- Test procedure.
- Expected result.
- Limitations.

SentinelForge makes that process visible. It is meant to show how I reason about detection quality, not just that I can write syntax in different formats.

## Technical Growth Narrative

SentinelForge gives a clear growth path from documentation-first detection work toward deeper engineering maturity.

### Current Stage

- Building consistent detection documentation.
- Writing Sigma-first detections.
- Translating detection logic into Splunk SPL and Sentinel KQL.
- Creating synthetic sample telemetry.
- Adding Python utilities for validation and indexing.
- Documenting limitations honestly.

### Near-Term Growth

- Add Markdown section validation.
- Add Sigma YAML parsing.
- Add sample-log field validation.
- Validate one detection against controlled lab telemetry.
- Capture evidence and update detection documentation.

### Longer-Term Growth

- Build stronger lab workflows.
- Add Wazuh only when it supports detection validation.
- Add Grafana dashboards only after meaningful validation data exists.
- Expand detection coverage without lowering documentation quality.
- Improve cross-platform translation support through the Translation Engine roadmap.

## LinkedIn Authority Positioning

Recommended themes:

- Detection engineering is more than writing queries.
- Telemetry assumptions decide whether detections work.
- False positives and limitations are part of professional detection writing.
- Draft detection coverage is not the same as validation.
- Good Blue Team projects should show reasoning, evidence, and restraint.

Example LinkedIn positioning:

> I am using SentinelForge to document my growth into Detection Engineering and Security Engineering. The project focuses on Sigma-first detections, SIEM translation, MITRE ATT&CK mapping, synthetic telemetry, and validation planning. My goal is to show practical Blue Team thinking: what data is required, why the logic should work, where it can fail, and how it should be tested before being trusted.

Post ideas:

- "Why a detection is not validated just because the query exists."
- "How I structure a Windows brute force detection."
- "What I learned translating Sigma logic into SPL and KQL."
- "Why false positives belong in every detection writeup."
- "Building SentinelForge: honest progress toward a Detection Engineering lab."

## CV Wording

### CV Headline

Emerging Detection Engineer / Security Engineer focused on Blue Team detection development, SIEM query translation, MITRE ATT&CK mapping, Python automation, and practical validation workflows.

### Project Bullet

- Built SentinelForge, an open-source Blue Team detection engineering lab with documented Windows detections, Sigma rules, Splunk SPL and Microsoft Sentinel KQL translations, MITRE ATT&CK mapping, synthetic sample telemetry, Python validation utilities, and a roadmap toward controlled lab validation.

### Skills Line

Detection Engineering, Sigma, Splunk SPL, Microsoft Sentinel KQL, MITRE ATT&CK, Windows Security Events, Python, Docker, technical documentation, validation planning.

### Honest Status Line

Current project status: MVP lab foundation with draft detections, synthetic sample telemetry, basic validation utilities, and planned controlled telemetry validation.

## Portfolio Wording

### Portfolio Summary

SentinelForge is my open-source Blue Team Detection Engineering Lab. It demonstrates how I design and document detections, map them to MITRE ATT&CK, translate them across Sigma, Splunk SPL, and Sentinel KQL, and prepare validation workflows using synthetic telemetry and Python utilities.

### Portfolio Project Description

SentinelForge focuses on detection engineering process and credibility. Each detection is treated as an engineering artifact with objective, telemetry requirements, logic, SIEM translations, false positives, tuning notes, test procedure, expected result, and limitations.

The project is currently an MVP lab foundation. It does not claim production readiness or lab-validated detections yet. The next milestone is controlled validation evidence for one detection end to end.

### Portfolio Callout

Best proof points:

- Five documented Windows detections.
- Sigma, Splunk SPL, and Sentinel KQL coverage.
- MITRE ATT&CK mapping.
- Synthetic sample logs.
- Python validation and index generation utilities.
- Validation framework and testing playbooks.
- Windows brute force technical case study.

## Phrases To Use

- "Emerging Detection Engineer / Security Engineer."
- "Detection engineering lab foundation."
- "Draft detections with documented assumptions."
- "Sigma-first detection workflow."
- "Cross-platform SIEM translation awareness."
- "Validation workflow in progress."
- "Controlled telemetry validation is the next milestone."
- "False positives and limitations are part of the detection design."

## Phrases To Avoid

- "Production-ready SOC platform."
- "Fully validated detections."
- "Enterprise monitoring solution."
- "Live Wazuh/Grafana SOC lab."
- "Expert detection engineer" unless supported by professional experience.
- "Proven SIEM detections" before backend validation exists.

## Interview Close

If asked what SentinelForge says about me:

> SentinelForge shows that I am serious about Detection Engineering because I am not only writing detections, I am documenting the reasoning behind them. I am learning to think about telemetry, field mapping, false positives, tuning, validation, and platform differences. The project is still growing, but it reflects the way I want to work: clear assumptions, defensive purpose, practical testing, and honest limitations.
