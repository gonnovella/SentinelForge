# Wazuh Lab Foundation

## Purpose

This folder is reserved for future Wazuh configuration and notes.

Wazuh will be used later as a local security monitoring component for collecting and reviewing endpoint/security telemetry during detection validation.

## Current Status

- Wazuh is not deployed.
- No manager, indexer, dashboard, or agent configuration is included yet.
- The current Docker Compose file does not start Wazuh services.

## Planned Use

Wazuh may be added when the project needs:

- Local ingestion of Windows or Linux security events.
- Alert review for controlled lab activity.
- A place to test detection workflow concepts before translating them to other SIEM formats.

## Prerequisites

- Docker Desktop.
- Enough local CPU and memory for a multi-service stack.
- Controlled test telemetry with documented fields.

## Limitations

- A full Wazuh deployment is heavier than the current lab foundation.
- Wazuh-specific rules are not part of the first detection pack.
- Adding Wazuh before sample telemetry exists may add complexity without improving validation.

## Next Steps

- Validate the first detections with sample logs or direct SIEM queries.
- Add Wazuh only when there is a clear ingestion and validation use case.
- Document any Wazuh-specific field mappings when they are introduced.
