# SentinelForge v0.2 Strategic Roadmap

## Purpose

This roadmap defines a practical `v0.2` strategy for SentinelForge after the initial `v0.1.0` Detection Engineering MVP.

The goal of `v0.2` is to move SentinelForge from a Windows-only detection foundation toward a broader, more credible Detection Engineering portfolio while improving validation quality and avoiding inflated claims.

## v0.2 Positioning

Recommended release name:

```text
SentinelForge v0.2 - Validation Quality And Detection Pack Expansion
```

Core message:

> v0.2 expands SentinelForge strategically into Linux and cloud detection planning while strengthening validation, translation, ATT&CK coverage, visuals, and open-source credibility.

v0.2 should not be positioned as production-ready or fully validated. It should be positioned as a stronger detection engineering lab foundation.

## Strategic Principles

- Improve validation before adding large detection volume.
- Add small detection packs rather than disconnected individual rules.
- Keep telemetry assumptions explicit.
- Use MITRE ATT&CK mapping only when justified.
- Treat Translation Engine output as draft until reviewed.
- Build visuals from real repository data and validation evidence.
- Use community-facing docs and issues to make the project easier to contribute to.

## Priority Workstreams

## 1. Validation Foundation

Validation is the highest-priority `v0.2` workstream because it increases credibility across every future pack.

### Goals

- Extend `scripts/validate_rules.py` to check required Markdown sections.
- Add Sigma YAML parsing or document the selected Sigma validation tool.
- Add sample-log field validation.
- Add validation status metadata or a simple validation table.
- Document one detection validation result as far as the current lab allows.

### Success Criteria

- CI checks more than file coverage.
- Missing detection documentation sections fail validation.
- Sample logs are checked against documented required fields.
- At least one detection has an evidence note with current validation level, test input, expected result, actual result, and limitations.

### Non-Goals

- Claiming detections are production-ready.
- Measuring false positive rates without real environment data.
- Building dashboards before validation data exists.

## 2. Linux Detection Pack

Linux should be the first non-Windows expansion because it is practical, widely understood, and useful for Blue Team interviews.

### Scope

Create a small Linux detection pack only after detection template and validation checks improve.

Recommended first Linux pack:

| Candidate Detection | Example Telemetry Assumption | ATT&CK Candidate |
| --- | --- | --- |
| SSH brute force | Linux authentication logs or normalized authentication events with source IP, username, result, and timestamp | `T1110.001` |
| Successful SSH login after failures | Authentication logs with failed and successful SSH events for same user/source | `T1078` and `T1110.001` |
| New privileged user or sudoer change | Audit logs, `/etc/sudoers` monitoring, or account management logs | `T1136` or privilege escalation technique after review |
| Suspicious cron persistence | File monitoring or process/log telemetry for cron job creation | `T1053.003` |
| Suspicious shell command execution | Process telemetry with command line and parent process context | depends on behavior |

### Field Constraints

Do not invent Linux fields. Each detection must state whether it assumes:

- Raw `/var/log/auth.log` style logs.
- Auditd events.
- Sysmon for Linux.
- Wazuh-normalized fields.
- Elastic/ECS-normalized fields.
- Custom parser output.

### Success Criteria

- At least two Linux detections are documented as draft rules.
- Each has explicit telemetry assumptions and limitations.
- No Linux detection is marked validated without lab evidence.

## 3. Cloud Detection Pack

Cloud expansion should start narrow. A broad multi-cloud pack would be impressive-looking but weak without clear schemas.

### Recommended Approach

Pick one initial cloud source for `v0.2` planning:

- Microsoft Entra ID sign-in and audit logs, or
- AWS CloudTrail management events.

Choose one source first, document why, and avoid mixing providers until field assumptions are clear.

### Candidate Cloud Detections

| Candidate Detection | Example Telemetry Assumption | ATT&CK Candidate |
| --- | --- | --- |
| Multiple failed cloud logins | Cloud sign-in logs with user, source IP, result, timestamp | `T1110` |
| Successful login after failures | Sign-in logs with failed and successful events for same user/source | `T1078` |
| MFA disabled for account | Cloud audit logs for authentication method or policy changes | `T1556` after source review |
| Privileged role assignment | Cloud audit logs for role or directory role assignment | `T1098` |
| New access key or credential created | Cloud audit logs for access key or credential creation | `T1098` or cloud-specific mapping after review |

### Field Constraints

Cloud logs vary heavily. Each detection must identify:

- Provider.
- Log source.
- Event name or operation.
- Actor field.
- Target resource or account field.
- Source IP field if used.
- Result/status field if used.
- Time field.

### Success Criteria

- A cloud detection pack plan exists with one selected provider.
- At least one cloud detection is drafted only if field assumptions are documented.
- Cloud detections are not described as validated until tested against controlled or sample provider logs.

## 4. Detection Pack Structure

v0.2 should introduce a consistent way to group detections by platform or domain.

### Recommended Pack Model

```text
detections/
  sigma/
  splunk/
  sentinel-kql/
  elastic/
docs/
  detections/
  packs/
```

Recommended pack docs:

- `docs/packs/windows-initial.md`
- `docs/packs/linux-foundation.md`
- `docs/packs/cloud-foundation.md`

Each pack should include:

- Purpose.
- Detection list.
- Required telemetry.
- Current validation status.
- MITRE coverage.
- Known limitations.
- Planned tests.

### Success Criteria

- Windows initial pack is documented.
- Linux and cloud packs are scoped before large rule additions.
- Detection index can be filtered or grouped manually by pack.

## 5. ATT&CK Navigator

ATT&CK Navigator support should show coverage honestly.

### MVP Approach

Create a simple ATT&CK coverage summary before creating a full Navigator layer.

Recommended steps:

1. Generate or maintain a technique coverage table.
2. Add validation status next to each technique.
3. Create a Navigator layer only after technique coverage expands beyond the first five detections.

### Future Artifact

Recommended future path:

```text
docs/assets/attack-navigator/sentinelforge-layer-v0.2.json
```

Layer metadata should include:

- Detection count per technique.
- Validation status.
- Link or comment pointing to detection docs.
- Clear label that coverage does not equal validation.

### Success Criteria

- ATT&CK coverage summary exists.
- Navigator plan is documented.
- No heatmap implies broad coverage or validated protection.

## 6. Translation Engine MVP

The Translation Engine should move from design scaffold to useful introspection in `v0.2`.

### v0.2 Goals

- Read Sigma files.
- Extract basic metadata.
- List fields used by each rule.
- Identify unsupported Sigma constructs.
- Compare field names against a small compatibility map.
- Output a compatibility report.
- Avoid writing generated SIEM queries into reviewed detection folders.

### Recommended Output

```text
lab/translation-output/
```

Draft outputs should include:

- Source Sigma file.
- Fields used.
- Target platform field mapping.
- Unsupported constructs.
- Warnings.
- Review notes.

### Non-Goals

- Full automatic Sigma-to-SPL/KQL/Elastic conversion.
- Silent overwrite of reviewed rules.
- Claiming Elastic output is implemented before real drafts exist.

### Success Criteria

- `scripts/translation_engine_design.py` evolves into or is paired with a simple Sigma introspection utility.
- Output is reviewable by a human analyst.
- Translation limitations are visible.

## 7. Visual Maturity

v0.2 should improve visuals, but only with evidence-backed assets.

### MVP Visuals

Create visuals based on current repository truth:

- README first screen.
- Detection index.
- Validation command output.
- Windows brute force case study.
- Detection lifecycle diagram.
- Validation level table.

### Evidence-Based Visuals

Create after validation evidence exists:

- Source event screenshot.
- Query output screenshot.
- Validation evidence note.
- Updated detection doc with result.

### Avoid

- Fake alert volume.
- Fake SOC dashboards.
- Grafana panels without real data.
- ATT&CK heatmaps that imply broad coverage.

### Success Criteria

- At least three public screenshots or diagrams exist.
- Every visual links back to real repository evidence.
- No visual implies production readiness.

## 8. Community Credibility

v0.2 should make SentinelForge easier to review and contribute to.

### Goals

- Add a detection template.
- Add a validation note template.
- Add required Markdown section validation to CI.
- Add clear `good first issue` items.
- Keep issue labels and milestones aligned with the roadmap.
- Publish conservative release notes.

### Useful Issues

- Add Markdown section validation.
- Add Sigma parsing.
- Add sample-log field validation.
- Add Windows pack documentation.
- Draft Linux foundation pack.
- Draft cloud foundation pack.
- Add ATT&CK coverage summary.
- Add first validation evidence note.

### Success Criteria

- A new contributor can understand how to add a detection.
- CI catches basic documentation drift.
- Roadmap and issues match implemented scope.
- Release notes separate shipped work from planned work.

## Suggested v0.2 Milestones

### Milestone 1: Validation Quality

Deliverables:

- Markdown section validation.
- Sample-log field validation.
- Sigma parsing decision.
- One validation evidence note.

### Milestone 2: Detection Pack Structure

Deliverables:

- Pack documentation format.
- Windows initial pack doc.
- Linux foundation pack plan.
- Cloud foundation pack plan.

### Milestone 3: Translation Engine Introspection

Deliverables:

- Sigma metadata and field extraction.
- Field compatibility report.
- Warnings for unsupported constructs.

### Milestone 4: Visual And Community Polish

Deliverables:

- Evidence-backed screenshots or diagrams.
- Detection template.
- Validation note template.
- Updated GitHub issues and release notes.

## v0.2 Exit Criteria

SentinelForge is ready for `v0.2` when:

- Validation checks go beyond file existence.
- At least one detection has documented validation evidence at the highest honest level available.
- Detection packs are organized by domain.
- Linux and cloud expansion are scoped with explicit telemetry assumptions.
- Translation Engine MVP produces a useful compatibility or introspection report.
- ATT&CK coverage is summarized honestly.
- Visual assets show real project evidence.
- Community contribution path is clearer than in `v0.1.0`.

## Risks

- Adding too many detections before validation improves.
- Claiming Linux or cloud coverage without telemetry proof.
- Creating dashboards before useful data exists.
- Treating ATT&CK coverage as detection quality.
- Building automatic translation before field compatibility is understood.

## Recommended First v0.2 Task

Start with validation:

```text
Extend scripts/validate_rules.py to check required Markdown detection sections.
```

Reason:

- It improves every current and future detection.
- It is easy to explain in GitHub Actions.
- It supports community credibility.
- It prevents detection pack expansion from reducing documentation quality.
