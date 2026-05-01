# Release Plan

## Purpose

This file outlines a conservative release plan for SentinelForge.

Releases should describe what is actually present in the repository and should not imply production readiness.

## Versioning Approach

Use simple pre-1.0 releases while the project is still a portfolio lab:

- `v0.1.0` for the first reviewable MVP.
- `v0.2.0` for detection expansion.
- `v0.3.0` for first controlled validation evidence.
- `v0.4.0` for documentation and portfolio polish.

## v0.1.0 Initial Detection Engineering MVP

Scope:

- First detection pack present.
- Detection coverage validation available.
- Detection index generated.
- Synthetic sample logs documented.
- Minimal Docker lab foundation documented.
- Open-source governance files present.
- GitHub issue templates, pull request template, and basic validation workflow present.

Release checklist:

- Run `python scripts/validate_rules.py`.
- Run `python scripts/generate_detection_index.py`.
- Confirm sample JSON files parse.
- Confirm the GitHub validation workflow mirrors the local checks.
- Review README limitations.

Release notes should state:

- Detections are draft/test content.
- Synthetic sample logs are included for review.
- Wazuh and Grafana are not deployed.

## v0.2.0 Detection Expansion

Scope:

- Add a small number of additional Windows detections.
- Keep Sigma, Splunk SPL, Sentinel KQL, and Markdown documentation coverage complete.
- Add or update sample logs only when field assumptions are clear.

Release checklist:

- Confirm every detection has complete file coverage.
- Confirm every detection doc includes required sections.
- Review MITRE ATT&CK mappings.

## v0.3.0 Lab Validation

Scope:

- Add first controlled validation evidence.
- Improve sample-log validation.
- Decide whether Wazuh should be introduced.

Release checklist:

- Document event source and collection method.
- Remove or anonymize sensitive data.
- Record limitations for each validation result.

## v0.4.0 Documentation Polish

Scope:

- Add reviewer walkthrough.
- Add public screenshots from real repository evidence.
- Refine CV/portfolio language after validation progress.

Release checklist:

- README reflects current status.
- No production-readiness claims are added.
- Links and commands are reviewed.

## Release Guardrails

- Do not release detections as validated until there is documented evidence.
- Do not add heavy lab services without a clear validation use case.
- Do not include real usernames, domains, IP addresses, or company names in sample data.
- Keep release notes concise and accurate.
