# Visual Production Plan

## Purpose

This plan defines how to produce visual assets for SentinelForge with maximum credibility and minimal complexity.

The goal is to make the project easier to understand on GitHub, LinkedIn, and a CV without creating fake dashboards or implying validation that has not happened.

## Visual Strategy

Prioritize visuals that prove structure and reasoning:

1. Repository quality.
2. Detection coverage.
3. Detection logic and documentation.
4. Validation status.
5. Architecture and roadmap.

Avoid visuals that only look impressive:

- Fake alert volume.
- Fake SOC dashboards.
- Grafana panels without real data.
- Wazuh screenshots before Wazuh is deployed.
- MITRE heatmaps that imply broad coverage from only five detections.

## GitHub Screenshots

### README Overview

Purpose:

- Create the first strong visual impression.

Content:

- Project title.
- One-paragraph overview.
- Current capabilities.
- Detection coverage table.

Use for:

- GitHub README image.
- LinkedIn launch post.
- CV project link preview.

Priority:

- High.

### Detection Index

Purpose:

- Show that detections have consistent platform coverage.

Content:

- `docs/detection-index.md`.
- Five detections.
- Sigma, Splunk SPL, Sentinel KQL coverage.
- MITRE mappings.

Use for:

- GitHub screenshots.
- Recruiter-facing project summary.

Priority:

- High.

### Detection Writeup

Purpose:

- Show detection engineering thinking.

Recommended targets:

- PowerShell encoded command.
- New local administrator account.

Content:

- Objective.
- Required telemetry.
- Detection logic.
- MITRE mapping.
- False positives.
- Limitations.

Use for:

- LinkedIn carousel.
- Interview discussion.
- CV portfolio evidence.

Priority:

- High.

### Validation Command Output

Purpose:

- Show basic automation and project hygiene.

Content:

```powershell
python scripts/validate_rules.py
```

Expected visual:

- Detection validation passed.
- Five detections have complete coverage.

Use for:

- GitHub README.
- LinkedIn proof point.

Priority:

- High.

## Detection Dashboards

### MVP Detection Coverage Dashboard

Build format:

- Markdown table first.
- Optional static PNG later.

Widgets:

- Total detections.
- Sigma coverage.
- Splunk SPL coverage.
- Sentinel KQL coverage.
- Documentation coverage.
- MITRE mappings.
- Sample log availability.

Data source:

- `docs/detection-index.md`.
- `scripts/validate_rules.py`.

Why it works:

- Credible because it is based on current repository files.

Priority:

- High.

### Detection Detail Dashboard

Build format:

- Single-page static visual or Markdown table.

Widgets:

- Detection name.
- ATT&CK technique.
- Required telemetry.
- Test scenario.
- False positive scenario.
- Tuning scenario.
- Current validation level.

Data source:

- `docs/testing-playbooks.md`.
- `docs/validation-framework.md`.

Why it works:

- Shows practical SOC thinking without needing fake alert data.

Priority:

- Medium.

### Validation Status Dashboard

Build format:

- Markdown table first.
- Grafana only after validation metadata exists.

Widgets:

- Detection.
- L1 coverage status.
- L2 synthetic sample review status.
- L3 parser/query check status.
- L4 controlled lab validation status.
- Evidence path.

Data source:

- Future validation notes under `lab/testing/`.

Why it works:

- Honest visual maturity model.

Priority:

- High after first validation note exists.

## Validation Screenshots

### MVP Validation Screenshots

Capture now:

- `validate_rules.py` success output.
- JSON parsing output for sample logs.
- Detection index after regeneration.

Capture after first controlled test:

- Source event.
- Query output.
- Validation notes.
- Updated detection documentation.

Recommended first detection:

- PowerShell encoded command.

Reason:

- Simple process creation telemetry.
- Easy expected result.
- Lower correlation complexity.

### Evidence Screenshot Rules

Every validation screenshot should show:

- Detection name.
- Data source.
- Test type: synthetic, lab-captured, or live.
- Expected trigger.
- Actual result.
- Limitation or caveat if applicable.

Do not capture:

- Sensitive hostnames.
- Real usernames.
- Real domains.
- Secrets or tokens.
- Production telemetry.

## Architecture Diagrams

### MVP Architecture Diagram

Format:

- Mermaid or static PNG.

Recommended flow:

```text
Detection idea
  -> Required telemetry
  -> Sigma rule
  -> SPL/KQL translations
  -> Detection documentation
  -> Synthetic sample logs
  -> Validation framework
  -> Future lab evidence
```

Use for:

- README.
- LinkedIn carousel.
- Interview explanation.

Priority:

- High.

### Lab Architecture Diagram

Format:

- Mermaid or static PNG.

Current-state diagram should show:

- Repository.
- Sample logs.
- Python validation utilities.
- Docker lab foundation.
- Planned Wazuh.
- Planned Grafana.

Important:

- Mark Wazuh and Grafana as planned, not deployed.

Priority:

- Medium.

### Detection Lifecycle Diagram

Format:

- Horizontal flow.

Stages:

- Behavior -> Telemetry -> Rule -> Translation -> Documentation -> Sample -> Validation -> Tuning.

Use for:

- Recruiter-friendly explanation.
- LinkedIn carousel.

Priority:

- High.

## MITRE Heatmap

### MVP Approach

Do not create a full ATT&CK heatmap yet.

Reason:

- Five detections are not enough to make a broad ATT&CK heatmap meaningful.
- A heatmap may imply coverage breadth the project does not have.

Better MVP visual:

| Technique | Detection |
| --- | --- |
| T1110.001 | Windows brute force |
| T1078 | Successful login after multiple failures |
| T1059.001 | PowerShell encoded command |
| T1136.001 | New local administrator account |
| T1053.005 | Suspicious scheduled task creation |

### Future Heatmap

Create an ATT&CK heatmap after:

- At least 10-15 detections exist.
- Each mapped technique has documented logic.
- Validation status can be shown separately from coverage.

Future heatmap should include:

- Technique coverage.
- Detection count.
- Validation level.
- Link to detection docs.

Priority:

- Low now, high later.

## LinkedIn Carousel Ideas

### Carousel 1: Project Launch

Slides:

1. SentinelForge: Blue Team Detection Engineering Lab.
2. Why I built it.
3. Current detection coverage.
4. Example detection structure.
5. Validation roadmap.
6. What comes next.

Best visuals:

- README screenshot.
- Detection coverage table.
- Detection lifecycle diagram.

### Carousel 2: One Detection Deep Dive

Recommended detection:

- PowerShell encoded command.

Slides:

1. Detection objective.
2. Required telemetry.
3. Sigma/SPL/KQL coverage.
4. False positives and tuning.
5. Validation plan.
6. Limitations.

Best visuals:

- Detection writeup screenshot.
- Query snippet screenshot.
- Validation framework excerpt.

### Carousel 3: Honest Validation Roadmap

Slides:

1. Draft detection is not validation.
2. Validation levels L0-L5.
3. Synthetic samples.
4. Parser/query checks.
5. Controlled lab validation.
6. Next milestone.

Best visuals:

- Validation framework table.
- Testing playbook excerpt.
- Lab testing folder structure.

### Carousel 4: Recruiter-Friendly Skills

Slides:

1. Detection engineering.
2. MITRE ATT&CK mapping.
3. Sigma rules.
4. Splunk SPL and Sentinel KQL.
5. Python validation utilities.
6. Documentation and limitations.

Best visuals:

- Detection index.
- Script output.
- README structure.

## Recruiter-Friendly Visuals

### Best First Impression

Use:

- README overview.
- Detection coverage table.
- Architecture diagram.
- Validation command output.

Why:

- Recruiters can understand these quickly without deep SIEM knowledge.

### Best Technical Credibility

Use:

- Detection writeup.
- Testing playbook.
- Validation framework.
- Query output after first controlled test.

Why:

- SOC managers and detection engineers want evidence of reasoning and validation.

### Best CV Attachment

Use:

- One-page project summary.
- Detection lifecycle diagram.
- Detection coverage table.
- Current limitations.

Why:

- Shows maturity and honesty in a compact format.

## Production Order

### Phase 1: No New Infrastructure

Create:

- README screenshot.
- Detection index screenshot.
- Detection writeup screenshot.
- Validation command screenshot.
- Architecture diagram.

Complexity:

- Low.

Credibility:

- High.

### Phase 2: Lightweight Generated Visuals

Create:

- Detection coverage PNG.
- Validation level table.
- Detection lifecycle diagram.
- Sample telemetry summary.

Complexity:

- Low to medium.

Credibility:

- High if labels are honest.

### Phase 3: First Evidence Visual

Create after one controlled test:

- Event screenshot.
- Query result screenshot.
- Validation notes screenshot.
- Updated detection doc screenshot.

Complexity:

- Medium.

Credibility:

- Very high.

### Phase 4: Premium Dashboards

Create only after validation metadata exists:

- Grafana validation overview.
- Wazuh alert review screenshot.
- ATT&CK coverage matrix.
- Evidence-linked dashboard.

Complexity:

- High.

Credibility:

- High only if backed by real evidence.

## Minimum Asset Set For Launch

Create these first:

1. README overview screenshot.
2. Detection index screenshot.
3. PowerShell encoded command writeup screenshot.
4. `validate_rules.py` terminal screenshot.
5. Simple architecture diagram.

This is enough for:

- GitHub README polish.
- LinkedIn launch post.
- CV project link.
- Recruiter review.

## Asset Storage

Recommended future folder:

```text
docs/assets/screenshots/
docs/assets/diagrams/
docs/assets/social/
```

Do not add large image files until they are actually used.

## Quality Checklist

Before publishing any visual:

- It reflects the current repository state.
- It does not imply production readiness.
- It does not imply lab validation unless evidence exists.
- It contains no sensitive data.
- It is readable on mobile.
- It supports one clear message.
- It links back to documentation or evidence.

## Strategic Recommendation

The highest credibility path is:

1. Publish clean repository screenshots.
2. Add a simple architecture diagram.
3. Validate one detection.
4. Capture evidence screenshots.
5. Build dashboards only after evidence exists.

Do not lead with Grafana. Lead with detection reasoning and proof.
