# GitHub Wow Factor Plan

## Purpose

This document defines practical improvements that can make SentinelForge stronger on GitHub, LinkedIn, and CV reviews without exaggerating the project's maturity.

The goal is a credible first impression: a recruiter should understand the project quickly, and a SOC manager or detection engineer should see honest technical structure.

## Impact Principles

- Lead with detection engineering, not tool branding.
- Show complete repository structure before dashboards.
- Use screenshots that prove real files, commands, and documentation.
- Keep validation status honest.
- Avoid visuals or badges that imply production readiness.
- Make the first 30 seconds of review easy.

## Best GitHub Topics

Recommended topics for the current repository:

- `detection-engineering`
- `blue-team`
- `cybersecurity`
- `soc`
- `sigma`
- `sigma-rules`
- `splunk`
- `splunk-spl`
- `microsoft-sentinel`
- `kql`
- `mitre-attack`
- `windows-security`
- `threat-detection`
- `security-automation`
- `python`

Optional later topics after implementation evidence exists:

- `wazuh`
- `grafana`
- `elastic-security`
- `attack-simulation`
- `atomic-red-team`

Do not add future-tool topics before the repository has working evidence for them. Planning documents are useful, but topics should reflect visible project substance.

## README Badges

Badges should communicate maturity without making unsupported claims.

Recommended current badges:

```markdown
![Status](https://img.shields.io/badge/status-MVP%20lab%20foundation-blue)
![Use](https://img.shields.io/badge/use-defensive%20security-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Detections](https://img.shields.io/badge/detections-5-lightgrey)
![Platforms](https://img.shields.io/badge/platforms-Sigma%20%7C%20Splunk%20%7C%20Sentinel-informational)
![License](https://img.shields.io/badge/license-MIT-green)
```

Add later:

- GitHub Actions validation badge after CI exists.
- Release badge after a tagged GitHub release exists.
- Coverage or validation-level badge only after validation metadata exists.

Avoid:

- Production-ready badges.
- Detection accuracy badges without test evidence.
- Wazuh, Grafana, or Elastic badges before working outputs exist.

## Profile Polish

### Repository Description

Use a short, searchable description:

```text
Blue Team Detection Engineering Lab with Sigma rules, Splunk SPL, Sentinel KQL, MITRE ATT&CK mapping, sample telemetry, and Python validation utilities.
```

### Pinned Repository Note

Recommended personal profile wording:

```text
SentinelForge: building a practical Blue Team Detection Engineering Lab focused on documented detections, SIEM translation, validation planning, and defensive security workflows.
```

### README Opening

The first screen should show:

- Project purpose.
- Current capabilities.
- Detection coverage table.
- Clear limitations.
- Defensive-use disclaimer.

Avoid placing long roadmap text before the detection coverage table.

### GitHub About Section

Recommended settings:

- Website: leave blank unless a real project page exists.
- Topics: use the current topics listed above.
- Releases: publish `v0.1.0` only when the current MVP state is clean.
- Packages: leave empty unless packages are actually published.

## Demo GIF Ideas

GIFs should be short, readable, and based on real repository behavior.

### GIF 1: Detection Coverage Validation

Flow:

1. Open terminal in repository.
2. Run `python scripts/validate_rules.py`.
3. Show successful coverage output.
4. Open `docs/detection-index.md`.

Recruiter impact:

- Shows automation and structure in under 20 seconds.

### GIF 2: Detection Walkthrough

Flow:

1. Open one Sigma rule.
2. Open matching Splunk SPL.
3. Open matching Sentinel KQL.
4. Open detection documentation.

Recommended detection:

- PowerShell encoded command.

Recruiter impact:

- Shows cross-platform detection engineering without requiring a live SIEM.

### GIF 3: Sample Telemetry Review

Flow:

1. Open one synthetic sample log.
2. Run `python -m json.tool` against it.
3. Open the related detection documentation.

Recruiter impact:

- Shows telemetry awareness while staying honest that samples are synthetic.

### GIF 4: Translation Engine Design

Flow:

1. Run `python scripts/translation_engine_design.py`.
2. Show targets and field mapping examples.
3. Open `docs/translation-engine.md`.

Recruiter impact:

- Positions SentinelForge as a cross-platform portfolio without pretending conversion is implemented.

## Screenshots Priority

### Priority 1: README First Screen

Capture:

- Project title.
- Overview.
- Current capabilities.
- Detection coverage table.

Use for:

- GitHub social preview.
- LinkedIn launch post.
- CV project evidence.

### Priority 2: Detection Index

Capture:

- Detection names.
- Sigma, Splunk, Sentinel coverage.
- MITRE technique mappings.

Use for:

- Recruiter and SOC manager first impression.

### Priority 3: One Detection Deep Dive

Capture:

- Objective.
- Required telemetry.
- Detection logic.
- False positives.
- Limitations.

Recommended page:

- `docs/detections/powershell_encoded_command.md`

Use for:

- Technical interview discussion.

### Priority 4: Validation Command Output

Capture:

```powershell
python scripts/validate_rules.py
```

Use for:

- Project hygiene proof.

### Priority 5: Translation Engine MVP

Capture:

- `docs/translation-engine.md`
- `python scripts/translation_engine_design.py`

Use for:

- Cross-platform detection engineering positioning.

## Recruiter First-Impression Improvements

### High Impact

- Add a compact badge row to the README.
- Place the detection coverage table near the top.
- Add one clean architecture diagram after the overview.
- Add a small "Current Status" note that says detections are draft/test content.
- Add a short "What this demonstrates" section for CV readers.

### Medium Impact

- Add a repository social preview image.
- Add a simple `docs/assets/screenshots/` folder once real screenshots exist.
- Add a one-page project summary image for LinkedIn.
- Add a "review this project in 5 minutes" section.

### Low Impact

- More badges.
- More planning documents.
- Decorative dashboards without evidence.
- Large GIFs that slow down the README.

## Open-Source Credibility Enhancements

### Already Present

- `LICENSE`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `CHANGELOG.md`
- Release notes under `docs/releases/`
- GitHub planning documents under `docs/github/`

### Next Credibility Additions

- `.github/ISSUE_TEMPLATE/bug_report.md`
- `.github/ISSUE_TEMPLATE/detection_request.md`
- `.github/ISSUE_TEMPLATE/documentation.md`
- `.github/pull_request_template.md`
- GitHub Actions workflow for:
  - `python scripts/validate_rules.py`
  - JSON parsing for sample logs
  - Markdown link check if kept simple
- A conservative `v0.1.0` GitHub release.
- A validation evidence folder after the first controlled test.

### Community Signals

- Keep issues small and actionable.
- Label planned work clearly.
- Do not mark planned features as shipped.
- Use release notes to separate completed work from roadmap.
- Keep limitations visible.

## Recommended MVP Polish Order

1. Add README badge row.
2. Add GitHub topics.
3. Add repository description.
4. Add one architecture diagram.
5. Capture README, detection index, detection writeup, and validation command screenshots.
6. Add issue templates and pull request template.
7. Add CI for current Python validation.
8. Publish `v0.1.0` as an initial detection engineering MVP.

## What To Avoid

- Fake alert screenshots.
- Fake production SOC dashboards.
- Broad ATT&CK heatmaps with only five detections.
- Badges that claim validation or coverage not yet proven.
- Overly long README visuals that hide the actual detection work.
- Claims that Wazuh, Grafana, Elastic, or attack simulation are implemented before evidence exists.

## Bottom Line

The strongest GitHub impact comes from clarity, honesty, and proof.

For SentinelForge, the best next public-facing improvement is not a large dashboard. It is a clean README badge row, strong topics, a few real screenshots, and one validated detection evidence path.
