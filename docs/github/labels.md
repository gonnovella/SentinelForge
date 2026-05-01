# GitHub Labels

## Purpose

This file defines a sensible label set for managing SentinelForge issues.

Labels should stay practical and easy to understand.

## Type Labels

| Label | Use |
| --- | --- |
| `detection` | New or updated detection content |
| `documentation` | README, docs, writeups, templates |
| `automation` | Python scripts and validation helpers |
| `lab` | Docker lab, sample logs, Wazuh, Grafana |
| `planning` | Scope decisions before implementation |
| `bug` | Incorrect behavior or broken output |

## Platform Labels

| Label | Use |
| --- | --- |
| `sigma` | Sigma rules or Sigma validation |
| `splunk` | Splunk SPL detection logic |
| `sentinel-kql` | Microsoft Sentinel KQL detection logic |
| `wazuh` | Wazuh lab or Wazuh-specific notes |
| `grafana` | Grafana dashboards or provisioning |

## Workflow Labels

| Label | Use |
| --- | --- |
| `validation` | Testing, parser checks, controlled evidence |
| `sample-logs` | Synthetic or controlled telemetry samples |
| `mitre` | MITRE ATT&CK mapping work |
| `portfolio` | CV/recruiter-facing polish |
| `maintainability` | Repo structure, templates, standards |

## Difficulty Labels

| Label | Use |
| --- | --- |
| `good first issue` | Small, well-scoped task |
| `help wanted` | Useful external contribution |

## Priority Labels

| Label | Use |
| --- | --- |
| `priority: high` | Blocks validation or project clarity |
| `priority: medium` | Useful near-term improvement |
| `priority: low` | Nice-to-have cleanup |

## Suggested Defaults

- Most detection work should use `detection`, one or more platform labels, `mitre`, and `validation`.
- Most README and portfolio work should use `documentation` and `portfolio`.
- Most lab work should use `lab` plus `sample-logs`, `wazuh`, or `grafana` as needed.
