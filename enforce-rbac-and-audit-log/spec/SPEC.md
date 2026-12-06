# enforce-rbac-and-audit-log

Enforce role-based permissions on every action and keep a tamper-evident (hash-chained) audit log

## Goal
Users can only do what their role allows, and any edit to the audit history is detected.

## Steps
1. Define roles -> permissions (viewer: read; editor: read/write; admin: + export/admin).
2. Check `can(role, perm)` server-side on every request; log denials too.
3. `admin.py audit-verify` daily; alert on failure.

## Edge cases
- Role changes take effect on the next request.
- Audit log growth: archive monthly, keep the last hash as the next genesis.

## Don'ts
- Don't check permissions only in the UI.
- Don't allow UPDATE/DELETE on the audit table.
