# Security Policy

## Project Scope

SentinelForge is a defensive security education and portfolio project. It contains detection rules, SIEM queries, documentation, synthetic sample logs, and local lab planning.

It is not a production security product and should not be treated as a validated control without independent testing.

## Defensive Use Only

Use this project only for:

- Blue Team learning.
- Detection engineering practice.
- SOC workflow education.
- Defensive lab validation.
- Portfolio development.

Do not use this project to support unauthorized access, evasion, exploitation, credential theft, or activity against systems you do not own or have permission to test.

## Reporting Security Issues

If you find a security issue in the project repository, scripts, documentation, or sample data:

1. Do not include secrets, real credentials, or sensitive logs in a public issue.
2. If GitHub Security Advisories are enabled, use a private advisory.
3. If private reporting is not available, open a GitHub issue with a minimal description and no sensitive details.

Examples of reportable issues:

- Accidental sensitive data in sample files.
- Unsafe instructions that could encourage misuse.
- Script behavior that could overwrite user data unexpectedly.
- Incorrect documentation that could lead to unsafe deployment assumptions.

## Supported Versions

SentinelForge does not currently publish stable releases. Security review applies to the latest public repository state.

## Data Handling

Contributions must not include:

- Real credentials or tokens.
- Customer, employer, or third-party telemetry.
- Real internal hostnames, usernames, domains, or IP inventories.
- Proprietary detection content without permission.

Use synthetic or properly sanitized data and label it clearly.

## Disclaimer

The project is provided as-is for educational and defensive purposes. Detections, queries, sample logs, and lab notes require local review and validation before any operational use.
