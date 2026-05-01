# Changelog

All notable changes to SentinelForge will be documented in this file.

This project follows a simple pre-1.0 changelog style. Dates use `YYYY-MM-DD`.

## Unreleased

### Added

- GitHub issue templates, pull request template, and basic validation workflow.
- Tracked Elastic target notes under `detections/elastic/`.
- First technical case study for Windows brute force detection.

### Changed

- Improved README launch polish with status badges, current status, and case study navigation.
- Refreshed architecture and project state documentation to match current repository structure.

### Planned

- Required Markdown section validation.
- Sigma YAML parsing or documented Sigma validation tooling.
- Sample-log field validation.
- First controlled telemetry validation evidence.

## 0.1.0 - Initial Detection Engineering MVP

### Added

- Professional README with project overview, quick start, detection coverage, roadmap, limitations, CV value, and defensive-use disclaimer.
- Five draft Windows detections with Sigma, Splunk SPL, Microsoft Sentinel KQL, and Markdown documentation.
- Detection index generated from repository detection files.
- Python utility for detection file coverage validation.
- Python utility for detection index generation.
- Synthetic sample logs for initial detection review.
- Minimal Docker lab foundation.
- Wazuh and Grafana planning notes.
- GitHub planning docs for issues, milestones, labels, and releases.
- Senior audit document.
- Screenshot and dashboard roadmap.
- Open-source governance files: `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, and `CHANGELOG.md`.
- Release notes for the Initial Detection Engineering MVP.

### Known Limitations

- Detections are draft/test content and are not lab-validated.
- Synthetic sample logs are not production or lab-captured evidence.
- Sigma, SPL, and KQL logic has not been verified in live SIEM tooling.
- Wazuh and Grafana are documented but not deployed.
- `generate_detection_docs.py` and `convert_sigma.py` are planned stubs, not implemented tools.
