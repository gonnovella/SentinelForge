# SentinelForge Local Lab

## Purpose

This folder contains the local lab foundation for SentinelForge.

The current lab is intentionally minimal. It provides a safe Docker Compose smoke test and a documented place to add Wazuh, Grafana, and sample telemetry later.

## Current Scope

- Confirm Docker can start a container from the repository.
- Keep lab folders organized for future Wazuh, Grafana, and sample log work.
- Provide synthetic sample logs for early detection review.
- Avoid heavy services until there is controlled telemetry to validate detections.

## Prerequisites

- Docker Desktop
- Git
- Python 3.11+

## Folder Layout

```text
lab/
  docker-compose.yml
  sample-logs/
  wazuh/
  grafana/
```

## Run The Foundation Check

From the repository root:

```powershell
docker compose -f lab/docker-compose.yml up --remove-orphans
```

Expected result:

- Docker pulls a small Alpine image if needed.
- The container prints the mounted repository and lab folders.
- The command exits after the check completes.

To clean up the stopped container:

```powershell
docker compose -f lab/docker-compose.yml down
```

## Future Wazuh Usage

Wazuh will be used later to collect and inspect endpoint/security telemetry that can support detection validation. It is not included in the current compose file because a full Wazuh deployment adds several services and should be introduced only when the validation workflow needs it.

## Future Grafana Usage

Grafana will be used later for dashboards once there is real lab telemetry or metrics to visualize. No dashboards are included yet.

## Limitations

- This is not a full SOC lab.
- Wazuh is not running.
- Grafana is not running.
- Synthetic sample logs are available under `lab/sample-logs/`.
- The current compose file does not validate detections or queries.

## Next Steps

- Use the synthetic sample logs to build a small validation workflow.
- Decide whether Wazuh should be added before or after sample log validation.
- Add Grafana only after there is data worth visualizing.
