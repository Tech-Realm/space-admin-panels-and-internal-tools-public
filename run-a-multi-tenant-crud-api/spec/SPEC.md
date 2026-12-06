# run-a-multi-tenant-crud-api

Run a multi-tenant JSON CRUD API (create, list, get, CSV export) where tenant isolation is enforced server-side

## Goal
Each tenant creates records, sees them in a list and exports them, and can never see another tenant's rows.

## Steps
1. Seed users with tenant + role (`admin.py seed users.json`).
2. `admin.py serve --port 8765` (localhost).
3. POST /api/<resource> to create, GET /api/<resource> to list, GET /api/<resource>.csv to export (admin).

## Edge cases
- Client-sent tenant_id is ignored by design.
- Unknown user -> 401; wrong role -> 403 (logged).

## Don'ts
- Don't expose it beyond localhost without SSO in front (see add-sso-with-keycloak).
