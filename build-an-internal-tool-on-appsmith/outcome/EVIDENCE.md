# Evidence: build-an-internal-tool-on-appsmith

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check build-an-internal-tool-on-appsmith`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: compose-glue-lints
    run: "python3 code/compose_lint.py code/docker-compose.yml --require-service appsmith"
    expect_regex: "RESULT OK"
  - name: linter-rejects-bad-compose
    run: "python3 code/compose_lint.py outcome/fixtures/bad-compose.yml"
    expect_exit: 1
    expect_regex: "not pinned"
  - name: boot-script-parses
    run: "bash -n code/boot_check.sh && echo ok"
    expect_stdout: "ok"
  - name: backend-contract
    run: "mkdir -p outcome/out && python3 code/admin.py --db outcome/out/ap.db --fixtures outcome/fixtures selftest"
    expect_regex: "RESULT OK"
rubric:
  - "Appsmith booted; table lists records from admin.py; form creates one; export button downloads CSV"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:36 | appsmith-docker | default | darwin-a8f040c2 | PASS | 0.82 |
| 2026-12-04T17:55:59 | appsmith-docker | default | darwin-a8f040c2 | PASS | 1.02 |
| 2026-12-04T17:56:00 | appsmith-docker | default | darwin-a8f040c2 | PASS | 0.95 |
| 2026-12-04T17:56:02 | appsmith-docker | default | darwin-a8f040c2 | PASS | 1.74 |
| 2026-12-04T18:07:50 | appsmith-docker | default | darwin-a8f040c2 | PASS | 1.31 |
| 2026-12-04T18:07:51 | appsmith-docker | default | darwin-a8f040c2 | PASS | 1.03 |
| 2026-12-04T18:07:52 | appsmith-docker | default | darwin-a8f040c2 | PASS | 0.88 |

## Inputs (fixtures)

- `outcome/fixtures/bad-compose.yml`
- `outcome/fixtures/users.json`

