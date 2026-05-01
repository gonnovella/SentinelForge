# Roadmap

## Purpose

This roadmap keeps SentinelForge focused on realistic Blue Team outcomes without presenting planned work as completed work.

## Phase 1: Foundation

Status: Complete for the initial baseline

- Establish repository structure.
- Create professional project documentation.
- Define detection documentation standards.
- Document architecture and project scope.
- Track current implementation state.

## Phase 2: First Detection Pack

Status: In progress

- Add the first five Sigma detections.
- Include required telemetry and field assumptions.
- Map the detection to MITRE ATT&CK.
- Document false positives, tuning notes, limitations, test procedure, and expected result.
- Add reviewed Splunk SPL translations.
- Add reviewed Microsoft Sentinel KQL translations.
- Validate detections with controlled telemetry before marking them complete.

## Phase 3: Validation Workflow

Status: In progress

- Expand validation beyond current file coverage checks.
- Add a repeatable documentation generation workflow.
- Use synthetic sample logs as the first validation input.
- Document test evidence for each validated detection.

## Phase 4: Local Lab

Status: In progress

- Build a minimal Docker Compose lab foundation.
- Add Wazuh components only when there is a clear validation use case.
- Add Grafana dashboards after telemetry and metrics are available.
- Keep the lab small enough to run and understand locally.

## Phase 5: Portfolio Polish

Status: Planned

- Add a concise project walkthrough.
- Add screenshots only from working components.
- Summarize detection engineering outcomes for CV and recruiter review.
- Keep claims tied to implemented and tested work.

## Backlog

- v0.2 strategic roadmap for validation quality, Linux/cloud expansion, ATT&CK coverage, Translation Engine MVP, visual maturity, and community credibility: [v0.2 Strategic Roadmap](roadmap-v0.2.md).
- Sigma to SPL conversion helper.
- Sigma to KQL conversion helper.
- Detection quality checklist.
- ATT&CK coverage summary.
- Elastic-compatible detection structure.
- CI checks for rule format and documentation completeness.

## Success Criteria

- Detections are documented consistently.
- Every completed detection includes limitations and false positives.
- Queries are understandable and mapped to realistic telemetry.
- Lab work supports validation rather than existing as unused infrastructure.
- The repository can be reviewed by a hiring manager or SOC lead without extra explanation.
