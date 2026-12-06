# Evidence: enforce-rbac-and-audit-log

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check enforce-rbac-and-audit-log`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: rbac-audit-selftest
    run: "mkdir -p outcome/out && python3 code/admin.py --db outcome/out/a.db --fixtures outcome/fixtures selftest"
    expect_regex: "tamper_detected_at=2"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:27:00 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.71 |
| 2026-12-04T10:10:36 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.64 |
| 2026-12-04T17:55:59 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.33 |
| 2026-12-04T17:56:00 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.74 |
| 2026-12-04T17:56:00 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.79 |
| 2026-12-04T18:07:50 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.9 |
| 2026-12-04T18:07:51 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.81 |
| 2026-12-04T18:07:52 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.77 |

## Inputs (fixtures)

- `outcome/fixtures/users.json`

