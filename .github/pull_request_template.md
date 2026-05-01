## Summary

Describe the change in a few sentences.

## Type Of Change

- [ ] Detection content
- [ ] Documentation
- [ ] Python automation
- [ ] Lab foundation
- [ ] GitHub/project maintenance

## Validation

Commands run:

```powershell
python scripts/validate_rules.py
```

Additional checks:

- [ ] Sample JSON files parse if edited.
- [ ] Detection index regenerated if detection files changed.
- [ ] Documentation links reviewed if Markdown changed.

## Detection Quality Checklist

- [ ] Telemetry assumptions are explicit.
- [ ] False positives are documented.
- [ ] Tuning notes are documented.
- [ ] Limitations are documented.
- [ ] MITRE ATT&CK mapping is justified.
- [ ] No production-readiness or validation claim was added without evidence.

## Safety Checklist

- [ ] No real credentials, tokens, customer data, or sensitive logs.
- [ ] No real internal hostnames, domains, usernames, or IP inventories.
- [ ] Content is defensive and educational.
