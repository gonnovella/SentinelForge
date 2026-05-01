# Screenshots And Dashboard Plan

## Purpose

This plan defines realistic visuals for SentinelForge that can improve GitHub, LinkedIn, and CV presentation without exaggerating the project's maturity.

The goal is visual credibility: screenshots should show documented detection engineering work, validation progress, and lab structure. They should not imply a production SOC or validated detections before that evidence exists.

## Visual Principles

- Show real repository artifacts first.
- Add dashboards only when there is data behind them.
- Prefer clear technical screenshots over decorative visuals.
- Avoid fake SOC dashboards with invented alert volume.
- Make every screenshot explain one concrete capability.

## Dashboard Types

### Detection Coverage Dashboard

Purpose:

- Show which detections have Sigma, Splunk SPL, Sentinel KQL, documentation, MITRE mapping, and sample logs.

Best source:

- Generated from `docs/detection-index.md` and repository file checks.

Recruiter impact:

- Quickly communicates structure, completeness, and organization.

Status:

- Good MVP visual candidate.

### Detection Validation Dashboard

Purpose:

- Show validation status per detection: not tested, synthetic sample reviewed, lab tested, SIEM tested.

Best source:

- Future validation metadata or a small manually maintained table.

Recruiter impact:

- Shows maturity and honesty about what is proven.

Status:

- High-value next visual, but only after validation status tracking exists.

### MITRE ATT&CK Coverage Dashboard

Purpose:

- Show current ATT&CK techniques covered by detections.

Best source:

- Detection docs and Sigma tags.

Recruiter impact:

- Familiar visual language for cybersecurity reviewers.

Status:

- Useful after more detections exist. Current coverage is too small for a strong heatmap.

### Sample Telemetry Review Dashboard

Purpose:

- Show synthetic sample log counts, event IDs, supported detections, and required fields.

Best source:

- `lab/sample-logs/*.json`.

Recruiter impact:

- Demonstrates that detections are tied to telemetry assumptions.

Status:

- Good MVP visual candidate if clearly labeled synthetic.

### Lab Architecture Dashboard

Purpose:

- Show project components: detections, scripts, sample logs, Docker lab foundation, planned Wazuh/Grafana.

Best source:

- Static diagram or README section.

Recruiter impact:

- Helps non-specialist reviewers understand the project quickly.

Status:

- Good LinkedIn/GitHub visual candidate.

### Future Wazuh/Grafana Dashboard

Purpose:

- Show actual ingestion, alert review, validation status, and detection results.

Best source:

- Future Wazuh/Grafana lab data.

Recruiter impact:

- Strong only if the dashboard is backed by real controlled telemetry.

Status:

- Not an MVP visual. Do not build before data exists.

## Key Widgets

### MVP Widgets

- Total detections.
- Platform coverage: Sigma, Splunk SPL, Sentinel KQL, documentation.
- MITRE techniques covered.
- Synthetic sample log files available.
- Validation status: draft, synthetic sample only, lab validated, SIEM tested.
- Open limitations count or status notes.

### Detection Detail Widgets

- Detection title.
- Objective.
- Required telemetry.
- ATT&CK technique.
- Query links.
- False positives summary.
- Current validation status.

### Sample Log Widgets

- Event count by sample file.
- Event IDs represented.
- Supported detection.
- Synthetic/controlled/live status.
- Required fields present.

### Future Lab Widgets

- Wazuh alert count from controlled test.
- Detection triggered/not triggered.
- Sample event timeline.
- Host or source system under test.
- Query execution evidence.
- False positive notes.

## Sample Screenshot Priorities

### Priority 1: README Hero Screenshot

Content:

- Top of README with project overview and detection coverage table.

Why it matters:

- Best first impression for GitHub and LinkedIn.

Requirement before capture:

- README links and detection coverage must be current.

### Priority 2: Detection Index Screenshot

Content:

- `docs/detection-index.md` table showing five detections and platform coverage.

Why it matters:

- Shows completeness without requiring a dashboard.

Requirement before capture:

- Run `python scripts/generate_detection_index.py`.

### Priority 3: One Detection Writeup Screenshot

Content:

- A detection doc showing objective, telemetry, detection logic, MITRE mapping, false positives, and limitations.

Recommended detection:

- PowerShell encoded command or new local administrator account.

Why it matters:

- Shows analyst thinking, not just code.

### Priority 4: Validation Script Screenshot

Content:

- Terminal output from `python scripts/validate_rules.py`.

Why it matters:

- Shows simple automation and repository quality control.

Requirement before capture:

- Command must pass cleanly.

### Priority 5: Synthetic Sample Log Screenshot

Content:

- Small excerpt from one synthetic JSON sample and the sample logs README.

Why it matters:

- Shows telemetry awareness.

Important note:

- Label as synthetic sample telemetry.

## MVP Visual Roadmap

### Step 1: Static Repository Screenshots

Create screenshots for:

- README overview.
- Detection index.
- One detection writeup.
- Validation script output.
- Sample logs README.

Output:

- Add images later under `docs/assets/screenshots/`.

### Step 2: Simple Coverage Graphic

Create a clean visual summary:

- Five detections.
- Three SIEM formats.
- Five MITRE techniques/mappings.
- Synthetic samples available.
- Validation pending.

Output:

- One PNG for GitHub README or LinkedIn post.

### Step 3: Validation Status Table

Add a small table showing:

- Detection name.
- Synthetic sample present.
- Lab telemetry tested.
- Sigma parsed.
- SPL tested.
- KQL tested.

Output:

- Markdown table first, dashboard later.

### Step 4: First Real Validation Screenshot

After one detection is tested:

- Capture query output.
- Capture sample event.
- Capture detection documentation update.

Output:

- One strong evidence screenshot for GitHub and CV.

## Future Premium Visuals

### Grafana Detection Engineering Overview

Only build after validation data exists.

Widgets:

- Detection coverage by platform.
- Validation status by detection.
- ATT&CK technique count.
- Sample telemetry count.
- Latest validation result.

### Wazuh Alert Review Screenshot

Only build after Wazuh ingests controlled telemetry.

Widgets:

- Alert generated by controlled test.
- Event details.
- Rule/detection context.
- Analyst note or triage status.

### ATT&CK Coverage Matrix

Only build after more detections exist.

Widgets:

- Techniques covered.
- Detection count per tactic.
- Validation status overlay.

### Detection Lifecycle Diagram

Useful for README and LinkedIn.

Flow:

- Telemetry requirement -> Sigma rule -> SPL/KQL translation -> sample log -> validation -> documentation.

### Portfolio One-Pager

Useful for LinkedIn and CV attachments.

Content:

- Project purpose.
- Detection coverage.
- Tools used.
- Validation status.
- Next milestone.

## Screenshots To Avoid For Now

- Fake SOC alert volume.
- Fake Grafana charts with invented data.
- Wazuh dashboards before Wazuh is deployed.
- Claims of validated detections without evidence.
- Busy dashboards that look impressive but do not explain detection engineering work.

## Recruiter Impact

Recruiters need to understand the project in seconds.

Best recruiter screenshots:

- README overview.
- Detection coverage table.
- Clean architecture diagram.
- Validation command passing.
- One readable detection writeup.

These visuals communicate:

- The project is organized.
- The topic is cybersecurity-relevant.
- The author can explain technical work.
- The work is honest about limitations.

## Strategic Recommendation

Do not prioritize Grafana first.

The strongest next visual is a validated detection evidence screenshot: one detection, one controlled event, one query result, one updated writeup. That will do more for credibility than a polished dashboard with synthetic numbers.
