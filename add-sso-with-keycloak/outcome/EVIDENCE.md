# Evidence: add-sso-with-keycloak

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check add-sso-with-keycloak`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: compose-glue-lints
    run: "python3 code/compose_lint.py code/docker-compose.yml --require-service keycloak db"
    expect_regex: "RESULT OK"
  - name: linter-rejects-bad-compose
    run: "python3 code/compose_lint.py outcome/fixtures/bad-compose.yml"
    expect_exit: 1
    expect_regex: "not pinned"
  - name: boot-script-parses
    run: "bash -n code/boot_check.sh && echo ok"
    expect_stdout: "ok"
  - name: oidc-discovery-good
    run: "python3 code/oidc_check.py outcome/fixtures/oidc-good.json --issuer https://sso.example.test/realms/internal"
    expect_regex: "RESULT OK"
  - name: oidc-discovery-bad-rejected
    run: "python3 code/oidc_check.py outcome/fixtures/oidc-bad.json"
    expect_exit: 1
    expect_regex: "no PKCE S256"
rubric:
  - "Keycloak booted; a test app logged in via OIDC code+PKCE; oidc_check passed against the live discovery URL"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:35 | keycloak-docker | default | darwin-a8f040c2 | PASS | 0.36 |
| 2026-12-04T17:55:58 | keycloak-docker | default | darwin-a8f040c2 | PASS | 0.44 |
| 2026-12-04T17:55:59 | keycloak-docker | default | darwin-a8f040c2 | PASS | 0.5 |
| 2026-12-04T17:55:59 | keycloak-docker | default | darwin-a8f040c2 | PASS | 0.52 |
| 2026-12-04T18:07:49 | keycloak-docker | default | darwin-a8f040c2 | PASS | 0.71 |
| 2026-12-04T18:07:50 | keycloak-docker | default | darwin-a8f040c2 | PASS | 0.8 |
| 2026-12-04T18:07:50 | keycloak-docker | default | darwin-a8f040c2 | PASS | 0.47 |

## Inputs (fixtures)

- `outcome/fixtures/bad-compose.yml`
- `outcome/fixtures/oidc-bad.json`
- `outcome/fixtures/oidc-good.json`

