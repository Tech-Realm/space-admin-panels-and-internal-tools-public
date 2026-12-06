<!-- lp:generated:start -->
# Admin panels & internal tools (RBAC, audit, multi-tenant, SSO) (public packs): pack index

Space `admin-panels-and-internal-tools-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### add-sso-with-keycloak 1.0.0

Add single sign-on with self-hosted Keycloak (OIDC, PKCE) and verify the discovery document an app depends on

Goal: Our internal tools log in through one IdP with OIDC + PKCE, and an app refuses a misconfigured IdP.

- path: `add-sso-with-keycloak/`
- keys: KC_PG_PASSWORD, KC_ADMIN_PASSWORD
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 5/5 via keycloak-docker · reliability 7/7

### build-an-internal-tool-on-appsmith 1.0.0

Build an internal tool on self-hosted Appsmith CE wired to our multi-tenant CRUD API (list, create, export)

Goal: Ops staff get a CRUD screen (table + form + export) over our data without us writing a frontend.

- path: `build-an-internal-tool-on-appsmith/`
- keys: none
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 4/4 via appsmith-docker · reliability 7/7

### enforce-rbac-and-audit-log 1.0.0

Enforce role-based permissions on every action and keep a tamper-evident (hash-chained) audit log

Goal: Users can only do what their role allows, and any edit to the audit history is detected.

- path: `enforce-rbac-and-audit-log/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via stdlib-sqlite · reliability 8/8

### run-a-multi-tenant-crud-api 1.0.0

Run a multi-tenant JSON CRUD API (create, list, get, CSV export) where tenant isolation is enforced server-side

Goal: Each tenant creates records, sees them in a list and exports them, and can never see another tenant's rows.

- path: `run-a-multi-tenant-crud-api/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via stdlib-http · reliability 8/8
<!-- lp:generated:end -->
