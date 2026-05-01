# Elastic Target Notes

## Purpose

This folder is reserved for future Elastic-compatible detection outputs.

Elastic support is currently planned, not implemented. SentinelForge should not claim Elastic detection coverage until query drafts are created, reviewed, and tested against a documented Elastic or Elastic Security schema.

## Current Status

- No Elastic queries are implemented yet.
- Sigma, Splunk SPL, and Microsoft Sentinel KQL are the current detection formats.
- Elastic field mapping is discussed in the Translation Engine MVP documentation.

## Field Compatibility Notes

Elastic deployments may use ECS-normalized fields, raw `winlog.event_data.*` fields, or custom ingestion mappings. A future Elastic target must make those assumptions explicit for each detection.

Examples that require review:

- Windows event ID may appear as `event.code` or an ingestion-specific field.
- Process paths may appear as `process.executable` or raw Windows event data.
- Command lines may appear as `process.command_line` or custom fields.
- Windows scheduled task content may require raw event data fields.

## Next Steps

1. Define the first supported Elastic schema target.
2. Map existing Sigma fields to that schema.
3. Generate draft Elastic queries into a review folder.
4. Test against controlled telemetry before adding detection coverage claims.
