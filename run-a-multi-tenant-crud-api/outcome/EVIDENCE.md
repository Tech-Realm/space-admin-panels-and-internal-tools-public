# Evidence: run-a-multi-tenant-crud-api

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check run-a-multi-tenant-crud-api`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: tenant-isolation-crud-export
    run: "mkdir -p outcome/out && python3 code/admin.py --db outcome/out/t.db --fixtures outcome/fixtures selftest"
    expect_regex: "records_seen=2"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:27:01 | stdlib-http | default | darwin-a8f040c2 | PASS | 0.73 |
| 2026-12-04T10:10:36 | stdlib-http | default | darwin-a8f040c2 | PASS | 0.62 |
| 2026-12-04T17:56:01 | stdlib-http | default | darwin-a8f040c2 | PASS | 0.89 |
| 2026-12-04T17:56:02 | stdlib-http | default | darwin-a8f040c2 | PASS | 1.35 |
| 2026-12-04T17:56:03 | stdlib-http | default | darwin-a8f040c2 | PASS | 1.17 |
| 2026-12-04T18:07:51 | stdlib-http | default | darwin-a8f040c2 | PASS | 0.75 |
| 2026-12-04T18:07:52 | stdlib-http | default | darwin-a8f040c2 | PASS | 0.91 |
| 2026-12-04T18:07:54 | stdlib-http | default | darwin-a8f040c2 | PASS | 1.27 |

## Inputs (fixtures)

- `outcome/fixtures/users.json`

