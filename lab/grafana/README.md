# Grafana Lab Foundation

## Purpose

This folder is reserved for future Grafana dashboards and provisioning files.

Grafana will be used later to visualize lab telemetry, validation status, or detection coverage when the project has data worth presenting.

## Current Status

- Grafana is not deployed.
- No dashboards or data sources are included yet.
- The current Docker Compose file does not start Grafana services.

## Planned Use

Grafana may be added when the project has:

- Detection validation results to track.
- Wazuh or other telemetry metrics to visualize.
- A simple dashboard that improves reviewer understanding.

## Prerequisites

- Docker Desktop.
- A documented data source.
- Stable fields or metrics to visualize.

## Limitations

- Grafana does not validate detections by itself.
- Dashboards should not be added before telemetry exists.
- Screenshots should only be used after dashboards are working locally.

## Next Steps

- Define the first dashboard objective after validation data exists.
- Keep dashboards small and focused on detection engineering outcomes.
