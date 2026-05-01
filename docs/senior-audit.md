# Senior Audit

## Scope

This audit reviews SentinelForge as a public cybersecurity portfolio project for recruiters, SOC managers, detection engineers, and open-source credibility.

The review is intentionally direct. It evaluates what is in the repository now, not what the project intends to become.

## Strengths

- The repository has a clear Blue Team focus: detection engineering, SIEM translation, MITRE ATT&CK mapping, and validation planning.
- The README is professional and avoids claiming production readiness.
- Each current detection has matching Sigma, Splunk SPL, Sentinel KQL, and Markdown documentation.
- Detection writeups include useful analyst sections: telemetry, logic, false positives, tuning notes, test procedure, expected result, and limitations.
- The project state file is concise and useful for resuming work.
- Synthetic sample logs are clearly marked as synthetic and avoid real usernames, domains, IPs, or company names.
- The Python utilities are simple and appropriate for the current maturity level.
- GitHub planning docs show maintainability thinking without creating fake completed work.
- Basic GitHub issue templates, pull request template, and CI validation workflow are present.
- Wazuh and Grafana are documented as future components instead of being presented as deployed.

## Weaknesses

- No detection has been validated against real or lab-captured telemetry.
- Sigma, SPL, and KQL logic has not been verified with actual backend parsers.
- The project currently demonstrates documentation discipline more than detection engineering depth.
- The synthetic logs are useful for review but do not prove detection correctness.
- The Sigma correlation rules may not work consistently across Sigma tooling and backends.
- Sentinel KQL assumes `WindowsEvent` and `EventData` extraction in a way that may differ by connector or workspace configuration.
- Splunk queries assume field extraction that may not exist in a default Windows ingestion setup.
- The Docker lab does not validate detections; it is only a smoke test.
- Wazuh and Grafana folders are planning placeholders, not operational lab components.
- `generate_detection_docs.py` and `convert_sigma.py` are planned stubs, which is honest but still unfinished.
- The CI workflow is intentionally basic and does not yet check Sigma syntax, Markdown sections, sample-log field requirements, or SIEM query validity.
- Git history, release tags, and repository settings still need to be checked in the actual GitHub repository before public launch.

## High Priority Fixes

1. Add validation checks for required Markdown detection sections.
2. Add Sigma YAML parsing with a documented local dependency or supported tool.
3. Validate at least one detection against controlled telemetry and document the result.
4. Extend CI beyond file coverage and JSON parsing.
5. Add a sample-log field validation script that checks required fields per detection.
6. Add a short reviewer walkthrough that explains how to inspect one detection end to end.

## Medium Priority Improvements

- Add a reusable detection documentation template.
- Add explicit field mapping notes for Sigma, Splunk, and Sentinel.
- Document which Windows audit policies are required for each detection.
- Keep `CONTRIBUTING.md` and `SECURITY.md` aligned as validation scope matures.
- Add basic tests for `validate_rules.py` and `generate_detection_index.py`.
- Add one screenshot only after a real local validation or dashboard exists.

## Low Priority Ideas

- Add Elastic-compatible detections after the current formats are validated.
- Add ATT&CK coverage summaries once there are more detections.
- Add Grafana only after validation metrics or useful telemetry exist.
- Add Wazuh only when it has a specific ingestion and validation role.
- Add release notes after the MVP validation checks are automated.
- Add richer badges only after stronger validation metadata exists.

## Detection Realism

The first five detections are reasonable beginner-to-intermediate Blue Team cases. They are recognizable SOC scenarios and the documentation explains assumptions clearly.

The main issue is that the detections are not yet proven. A detection engineer will want to see:

- Real parser output.
- Backend-specific query execution.
- Expected alert rows.
- Known false positive examples.
- Field mapping differences between Windows Security logs, Sysmon, Splunk, and Sentinel.

Current detection realism is acceptable for a portfolio foundation, but not enough for a detection engineering claim beyond "draft/test detections with documented assumptions."

## Documentation Quality

Documentation is the strongest part of the repository. It is structured, calm, and mostly honest.

The weakness is volume versus proof. There is now a lot of planning documentation compared with validation evidence. That is not fatal, but it changes the message: the project currently looks like a well-organized lab foundation, not a proven detection lab.

## GitHub Professionalism

The repository is close to looking public-ready, but the open-source maturity is still early.

Present basics:

- `.github/` issue templates
- CI workflow

Remaining gaps:

- Git history and releases

Until there is a tagged release and at least one validation evidence path, the project still looks like a polished portfolio foundation rather than a mature open-source detection lab.

## Portfolio Impact

The project is useful for a junior-to-intermediate Blue Team portfolio because it shows:

- Structured thinking.
- Detection documentation discipline.
- Awareness of multiple SIEM formats.
- Understanding that false positives and limitations matter.
- Restraint around lab claims.

The project does not yet prove:

- Operational SOC experience.
- Live SIEM engineering skill.
- Backend-specific query troubleshooting.
- Wazuh or Grafana implementation ability.
- Detection validation maturity.

## CV Perception

Good CV framing:

> Built a documented Blue Team detection engineering lab foundation with Sigma, Splunk SPL, Sentinel KQL, MITRE ATT&CK mapping, synthetic sample telemetry, and Python coverage checks.

Bad CV framing:

> Built a production-ready SOC lab with validated detections across Wazuh, Splunk, Sentinel, and Grafana.

The second framing would be inaccurate.

## Recruiter Perception

Recruiters will likely see this positively if the README stays clear and the repository is easy to navigate.

They will understand:

- The project has a coherent topic.
- The author can document technical work.
- The author understands Blue Team terminology.

They may not notice:

- Lack of live validation.
- Query portability issues.
- Basic CI and templates are present but still shallow.

Recruiters are not the hard audience. SOC managers and detection engineers are.

## SOC Manager Perception

A SOC manager will like the discipline but will not treat the detections as operationally proven.

Likely concerns:

- No evidence the queries run in a SIEM.
- No data source onboarding notes.
- No alert triage workflow.
- No test evidence.
- No measured false positive behavior.

To impress this audience, add one controlled-validated detection before adding ten more draft detections.

## Detection Engineer Perception

A detection engineer will appreciate the structure but challenge the implementation details.

Likely critiques:

- Sigma correlation portability is uncertain.
- SPL and KQL field assumptions need real ingestion examples.
- Synthetic logs are shaped to match the detections, so they are not strong validation.
- Scheduled task and PowerShell detections are common and need tuning context to stand out.
- ATT&CK mapping is acceptable, but some mappings are broad and need validation context.

This audience will care less about the README and more about whether the rules survive real telemetry.

## Overengineering

The project is not heavily overengineered in code, but it risks documentation overbuild.

Current overengineering risk:

- GitHub planning docs, Wazuh/Grafana planning, release planning, and multiple SIEM formats exist before one detection is validated.

This is manageable if the next work focuses on validation instead of more planning.

## Missing Features

- CI checks beyond basic file coverage and JSON parsing.
- Detection template.
- Required Markdown section validation.
- Sigma syntax validation.
- Sample-log schema validation.
- Real lab-captured telemetry.
- Evidence that SPL and KQL execute successfully.
- Minimal triage workflow for generated alerts.

## Next Strategic Roadmap

### Phase 1: Make The Current Pack Credible

- Extend CI beyond Python coverage checks and JSON parsing.
- Add Markdown section validation.
- Add Sigma parsing.
- Validate one detection end to end with controlled telemetry.

### Phase 2: Prove One Detection Deeply

- Pick PowerShell encoded command or local administrator creation.
- Capture real lab telemetry.
- Run Sigma/SPL/KQL or document backend limitations.
- Add expected result evidence.
- Update the detection doc with validation notes.

### Phase 3: Finalize Public Release Hygiene

- Tag a conservative `v0.1.0` release.
- Confirm repository topics, description, and release notes.
- Capture evidence-based screenshots only after validation exists.

### Phase 4: Expand Only After Validation

- Add one or two new detections.
- Require complete docs, sample logs, and validation notes.
- Avoid adding Wazuh/Grafana until there is a clear reason.

## Bottom Line

SentinelForge is a strong documentation-first portfolio foundation. It is not yet a proven detection engineering lab.

The next credible move is not more detections, more dashboards, or more planning. The next credible move is validation evidence.
