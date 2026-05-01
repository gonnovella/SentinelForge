# SentinelForge Project State

## Current Phase

Public MVP launch hardening complete; controlled detection validation pending.

## Completed Work

- Professional README and documentation baseline created.
- Five draft Windows detections added with Sigma, Splunk SPL, Sentinel KQL, and Markdown writeups.
- Detection index and detection coverage validation utility added.
- Synthetic sample logs added for the initial detection pack.
- Minimal Docker lab foundation added with Wazuh/Grafana planning notes.
- GitHub planning docs added for issues, milestones, labels, and releases.
- Open-source governance files added: license, contributing guide, security policy, and changelog.
- GitHub issue templates, pull request template, and basic validation workflow added.
- Validation framework and testing playbooks added for the initial detection pack.
- Translation Engine MVP design added for Sigma-to-SPL/KQL/Elastic planning.
- Elastic target folder now has explicit planned-scope documentation.
- First technical case study added for Windows brute force detection.

## Current Repository Capabilities

- Validates that each detection has matching Sigma, SPL, KQL, and documentation files.
- Generates `docs/detection-index.md`.
- Provides synthetic JSON samples for early parser/review work.
- Provides a lightweight Docker Compose smoke test for the lab folder.
- Provides a GitHub Actions workflow for current repository validation checks.
- Documents detection methodology, architecture, roadmap, CV impact, and current limitations.
- Defines validation levels, test scenarios, expected triggers, false positive scenarios, and tuning scenarios.
- Documents cross-platform translation constraints and target backend roadmap.
- Provides issue and pull request templates for future public collaboration.

## Known Limitations

- Detections are draft/test content and are not lab-validated.
- Synthetic logs are not production or lab-captured evidence.
- Sigma, SPL, and KQL logic has not been verified in live SIEM tooling.
- Wazuh and Grafana are documented but not deployed.
- `generate_detection_docs.py` and `convert_sigma.py` are planned stubs, not implemented tools.
- Translation Engine is design-only; it does not generate queries yet.
- GitHub Actions checks basic repository consistency only; they do not prove detection correctness.

## Open Decisions

- Which Sigma validation tool or dependency should be used.
- Whether to validate sample logs with a custom script or SIEM-specific tooling first.
- Which additional checks should be promoted into CI after Markdown section validation exists.
- When Wazuh adds enough value to justify a heavier local stack.
- Which detection category should be expanded next.

## Next 5 Recommended Tasks

1. Extend `scripts/validate_rules.py` to check required Markdown sections.
2. Add basic Sigma YAML parsing or documented Sigma validation tooling.
3. Create a sample-log field validation script.
4. Test one detection query against controlled telemetry and document the result.
5. Add the first sanitized validation note under `lab/testing/`.
