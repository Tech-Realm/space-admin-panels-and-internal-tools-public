# build-an-internal-tool-on-appsmith

Build an internal tool on self-hosted Appsmith CE wired to our multi-tenant CRUD API (list, create, export)

## Goal
Ops staff get a CRUD screen (table + form + export) over our data without us writing a frontend.

## Steps
1. `bash code/boot_check.sh` -> Appsmith on 127.0.0.1:8083.
2. Run `admin.py serve` on the host; in Appsmith add a REST datasource http://host.docker.internal:8765 with header X-User.
3. Build: Table widget <- GET /api/customers; Form -> POST; Button -> GET /api/customers.csv.
4. Alternatives: ToolJet (AGPL, flagged), Refine/React Admin (MIT) for code-first UIs.

## Edge cases
- Appsmith first boot is slow (several minutes).
- X-User header is a stand-in: put SSO (Keycloak) in front for real use.

## Don'ts
- Don't store DB passwords in app JSON exports.
- Don't use :latest.
