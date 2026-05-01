# AGENTS.md

## Project
SentinelForge is an open-source Blue Team Detection Engineering Lab.

## Goal
Build a realistic, modular and recruiter-friendly cybersecurity portfolio project focused on:
- Detection Engineering
- SOC operations
- MITRE ATT&CK mapping
- Sigma rules
- Splunk SPL
- Microsoft Sentinel KQL
- Wazuh/Grafana lab
- Python automation

## Working rules
- Work in small focused changes.
- Inspect existing files before editing.
- Do not rewrite the whole repo unless explicitly requested.
- Prefer minimal, clean, maintainable solutions.
- Do not invent telemetry, fields, tools or results.
- Every detection must include limitations and false positives.
- Keep documentation professional and CV-oriented.
- After every task, return only:
  1. Summary
  2. Files changed
  3. How to test
  4. Suggested next step

## Token-saving rules
- Be concise.
- Do not paste full files unless necessary.
- Prefer diffs and file paths.
- Avoid long explanations.
- Ask questions only if blocked.

## Detection standard
Every detection must include:
- Title
- Objective
- Required telemetry
- Detection logic
- Query or rule
- MITRE ATT&CK mapping
- False positives
- Tuning notes
- Test procedure
- Expected result

## Initial stack
- Docker
- Wazuh
- Sigma
- Python
- Grafana
- Splunk SPL
- Microsoft Sentinel KQL
- Elastic-compatible structure later