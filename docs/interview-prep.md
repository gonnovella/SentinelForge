# SentinelForge Interview Preparation Guide

## Purpose

This guide prepares the SentinelForge creator to discuss the project in recruiter screens, SOC analyst interviews, Detection Engineering interviews, and Security Engineering interviews.

The goal is to explain the project confidently without overstating maturity. SentinelForge is an MVP Blue Team Detection Engineering Lab foundation. It is not a production SOC platform and the current detections are not yet lab-validated.

## 30-Second Project Pitch

SentinelForge is my open-source Blue Team Detection Engineering Lab. I built it to show how I approach detections from objective, to telemetry requirements, to Sigma logic, to Splunk SPL and Sentinel KQL translations, to MITRE ATT&CK mapping, false positives, tuning, testing, and limitations.

The current MVP includes five draft Windows detections, synthetic sample logs, Python validation utilities, GitHub project hygiene, a validation framework, and a technical case study for Windows brute force detection. The next milestone is controlled validation evidence for one detection end to end.

## Why This Project Exists

SentinelForge exists because many cybersecurity portfolio projects show tools but do not show detection reasoning.

In real detection engineering, a query alone is not enough. A useful detection needs:

- A clear objective.
- Realistic telemetry.
- Explicit field assumptions.
- Detection logic that can be explained.
- MITRE ATT&CK mapping when justified.
- False positive analysis.
- Tuning guidance.
- A test procedure.
- Expected results.
- Limitations.

Interview answer:

> I built SentinelForge to make the detection engineering process visible. I wanted to show not only that I can write Sigma, SPL, and KQL, but that I understand why a detection exists, what telemetry it depends on, what could make it noisy, and what evidence is needed before calling it validated.

## Technical Decisions

### Sigma As Source Format

Decision:

- Use Sigma as the source detection format where possible.

Reason:

- Sigma is readable, detection-focused, and useful for describing logic independently of a single SIEM.

Tradeoff:

- Sigma support differs across tooling and correlation rules may not translate cleanly.

Interview answer:

> I used Sigma first because it keeps the detection intent readable and portable. I still treat SPL and KQL as reviewed translations rather than assuming Sigma automatically gives perfect backend queries.

### Splunk SPL And Sentinel KQL Targets

Decision:

- Provide Splunk SPL and Microsoft Sentinel KQL for each detection.

Reason:

- These are common SOC platforms and they show cross-platform detection thinking.

Tradeoff:

- Field names and schemas differ by collector, parser, Technology Add-on, and Sentinel table choice.

Interview answer:

> I included SPL and KQL to show platform awareness, but I keep the field assumptions visible. A query that looks correct can still fail if the backend uses different field names or table structures.

### Windows-Focused First Detection Pack

Decision:

- Start with Windows Security detections.

Reason:

- Windows authentication, PowerShell, local account changes, and scheduled tasks are common SOC investigation areas.

Tradeoff:

- The first pack is not broad coverage. It is a focused foundation.

Interview answer:

> I chose Windows first because the telemetry and SOC use cases are familiar and reviewable. I preferred five documented detections over many shallow rules.

### Synthetic Sample Logs

Decision:

- Add synthetic sample logs for early review.

Reason:

- They make field assumptions visible and support parser or structure checks without exposing real data.

Tradeoff:

- Synthetic logs do not prove detection behavior in a SIEM.

Interview answer:

> The synthetic logs are not validation evidence. They are a safe way to document expected event shape and support early testing before controlled lab telemetry exists.

### Minimal Lab Foundation

Decision:

- Keep Docker lab foundation minimal.

Reason:

- Wazuh and Grafana should only be added when there is meaningful telemetry or validation data to support them.

Tradeoff:

- The lab currently proves structure, not detection behavior.

Interview answer:

> I intentionally avoided adding heavy services just for appearances. I want Wazuh or Grafana to support validation, not create fake dashboard polish.

## Challenges

### Field Compatibility

Challenge:

- The same Windows event can appear differently across Sigma, Splunk, Sentinel, and Elastic.

How to explain:

> One of the main challenges is field mapping. For example, Windows Event ID may appear as `EventID`, `EventCode`, or `event.code` depending on platform. A professional detection has to state those assumptions instead of hiding them.

### Correlation Logic

Challenge:

- Brute force and successful-login-after-failures detections rely on time windows and grouping.

How to explain:

> Correlation rules are harder than single-event detections because the backend has to group events correctly over time. I documented that because Sigma correlation does not automatically mean every backend query will behave identically.

### Validation Maturity

Challenge:

- The detections are documented and file-complete, but not yet lab-validated.

How to explain:

> The project is currently strongest as a documented detection engineering foundation. The next credibility step is controlled telemetry validation. I am explicit about that because claiming validation without evidence would weaken the project.

### Documentation Volume Versus Evidence

Challenge:

- The repository has strong documentation but limited execution evidence.

How to explain:

> I see that as the current tradeoff. I built the foundation first so every future validation result has somewhere consistent to live. The next phase should shift from planning to proof.

## Detection Philosophy

Core principles:

- Start with behavior, not a tool.
- Define required telemetry before writing the query.
- Keep field assumptions explicit.
- Prefer high-signal logic over broad generic matching.
- Treat false positives as part of the detection design.
- Translate across platforms only after the core logic is clear.
- Do not call a detection validated until evidence exists.

Interview answer:

> My detection philosophy is that detections should be explainable and testable. I want every rule to answer: what behavior matters, what data proves it, what benign activity could match, and what evidence would show the detection works.

## MITRE Rationale

MITRE ATT&CK is used to describe adversary behavior, not to make a detection look more impressive.

Examples:

- Windows brute force maps to `T1110.001` because repeated failed logons against one account are consistent with password guessing.
- PowerShell encoded command maps to `T1059.001` because it detects PowerShell command execution behavior.
- New local administrator account maps to `T1136.001` because it identifies local account creation and administrator group addition.
- Suspicious scheduled task creation maps to `T1053.005` because it detects scheduled task persistence or execution setup behavior.

Interview answer:

> I use MITRE mapping when the detected behavior clearly matches a technique. I do not treat MITRE as proof of detection quality. The mapping helps explain the behavior, but telemetry, logic, false positives, and validation still matter more.

If challenged on broad mappings:

> Some mappings are necessarily broad at this stage. I would refine them as validation evidence and investigation context improve.

## Validation Strategy

SentinelForge uses validation levels:

- L0: Draft detection logic and documentation.
- L1: Repository coverage checked.
- L2: Synthetic sample reviewed.
- L3: Parser or query checked.
- L4: Controlled lab validated.
- L5: Environment tuned.

Current status:

- The initial detections are at L1.
- Synthetic samples are available for L2 review.
- No detection should be claimed as L3, L4, or L5 yet.

Planned validation path:

1. Confirm file coverage.
2. Validate sample JSON parsing.
3. Add sample-log field validation.
4. Add Sigma parsing or documented Sigma tooling.
5. Run one query in a target backend.
6. Generate controlled lab telemetry.
7. Capture expected and actual results.
8. Document evidence and limitations.

Interview answer:

> My validation strategy is staged. I separate file completeness from real detection proof. The current project can prove that detections are consistently structured. The next step is to prove one detection with controlled telemetry and backend query execution.

## Recruiter Questions

### What Is SentinelForge?

Answer:

> SentinelForge is my Blue Team Detection Engineering portfolio project. It shows how I design, document, translate, and prepare detections for validation across Sigma, Splunk SPL, and Microsoft Sentinel KQL.

### What Skills Does It Demonstrate?

Answer:

> It demonstrates detection engineering methodology, MITRE ATT&CK mapping, SIEM query translation awareness, Windows Security event understanding, Python automation, documentation discipline, and honest validation planning.

### Is It Production-Ready?

Answer:

> No. It is an MVP lab foundation and portfolio project. The detections are draft/test content until they are validated against controlled telemetry and backend execution.

### Why Should A Hiring Manager Care?

Answer:

> It shows how I think through security work. I am not just collecting tools; I am documenting objectives, telemetry, logic, false positives, tuning, expected results, and limitations.

### What Is The Most Impressive Part?

Answer:

> The strongest part is the structure and honesty. Each detection has matching rule/query formats and documentation, and the project clearly separates what exists from what still needs validation.

## Senior Engineer Questions

### How Do You Know The Detections Work?

Answer:

> At the current stage, I do not claim they are fully validated. I know the repository coverage is complete and the synthetic logs describe expected event shapes. The next proof step is parser/query execution and controlled telemetry validation.

### Why Use Sigma If SPL And KQL Still Need Review?

Answer:

> Sigma is useful for expressing detection intent in a platform-neutral way. But I do not assume conversion is perfect. I still review SPL and KQL because backend field names, operators, correlation behavior, and time handling can change the result.

### How Would You Tune The Windows Brute Force Detection?

Answer:

> I would start with account lockout policy and authentication baseline. Then I would review known scanners, service accounts, VPN/RDP patterns, and source IP context. I would avoid broad allowlists until ownership and expected behavior are confirmed.

### What Is The Biggest Technical Risk?

Answer:

> Field compatibility. A detection can be logically correct but fail if the SIEM does not extract `TargetUserName`, `IpAddress`, `CommandLine`, or `EventData` as expected.

### How Would You Validate One Detection End To End?

Answer:

> I would pick a simple detection like PowerShell encoded command. I would enable the required process creation logging in an isolated lab, run a benign encoded command, collect the event, verify the expected fields, run the Sigma or target query, compare expected and actual results, and document limitations.

### Why Not Add Wazuh And Grafana Immediately?

Answer:

> Because dashboards without meaningful telemetry can create false credibility. I want Wazuh and Grafana to support validation evidence, not just make the project look bigger.

### What Would You Improve First?

Answer:

> I would add required Markdown section validation, Sigma YAML parsing, and sample-log field validation, then validate one detection against controlled telemetry.

## Weaknesses And Honest Answers

### Weakness: No Lab-Validated Detections Yet

Honest answer:

> Correct. The detections are currently documented draft/test content. I would rather say that clearly than overclaim. The next milestone is one controlled validation evidence path.

### Weakness: Synthetic Logs Are Weak Evidence

Honest answer:

> Yes. Synthetic logs are useful for field-shape review and safe examples, but they do not prove SIEM behavior or false positive rates. They are an intermediate step.

### Weakness: SPL And KQL May Need Local Field Changes

Honest answer:

> Yes. Splunk and Sentinel schemas vary by ingestion method. That is why the docs call out field assumptions and why backend validation is a planned next step.

### Weakness: Too Much Documentation, Not Enough Execution

Honest answer:

> That is fair. I built documentation depth first so the project had a professional detection standard. The next phase should focus on execution evidence, not more planning.

### Weakness: First Detections Are Common

Honest answer:

> They are common by design. I chose recognizable SOC scenarios first so I could focus on structure, telemetry assumptions, translation, and validation workflow. More advanced detections should come after the validation process is stronger.

### Weakness: Translation Engine Is Design-Only

Honest answer:

> Correct. It is currently an architecture scaffold. I documented it to show the field-mapping problem and future approach, not to claim automatic conversion exists.

## Questions To Ask Interviewers

- How does your team validate new detections before deployment?
- Which SIEM or data lake schemas do your detections normally target?
- How do you handle field mapping differences across data sources?
- What does a good detection review look like on your team?
- How do analysts provide feedback on false positives?
- Do you use Sigma, native SIEM queries, or both?
- What would make a junior detection engineering project more useful to your team?

## Best Demo Flow During An Interview

1. Open the README and explain the current status.
2. Show the detection coverage table.
3. Run `python scripts/validate_rules.py`.
4. Open the Windows brute force case study.
5. Show the Sigma, SPL, and KQL versions of the same detection.
6. Open the synthetic sample log.
7. Explain what would be needed to move the detection from L1 to L4 validation.

This flow shows structure, technical reasoning, and honesty in under ten minutes.

## Closing Statement

Use this if asked what SentinelForge says about you:

> SentinelForge shows that I am building detection engineering skill in a structured way. I can define detection objectives, identify telemetry, write and translate rules, document false positives and tuning, map behavior to MITRE ATT&CK, and think clearly about validation. The project is not finished, but it shows the way I approach security engineering work: defensively, carefully, and with honest limitations.
