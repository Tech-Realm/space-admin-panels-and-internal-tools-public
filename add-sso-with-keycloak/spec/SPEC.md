# add-sso-with-keycloak

Add single sign-on with self-hosted Keycloak (OIDC, PKCE) and verify the discovery document an app depends on

## Goal
Our internal tools log in through one IdP with OIDC + PKCE, and an app refuses a misconfigured IdP.

## Steps
1. `bash code/boot_check.sh` -> Keycloak on 127.0.0.1:8084.
2. Create realm `internal`, a client per app (confidential or public+PKCE), roles mapped to our RBAC roles.
3. Check: `oidc_check.py http://127.0.0.1:8084/realms/internal/.well-known/openid-configuration`.
4. Alternatives: Authentik (MIT core, EE flagged), Auth.js (ISC) inside Next.js apps.

## Edge cases
- start-dev is HTTP and in-memory caches: use `start` with hostname + TLS for real use.
- Clock skew breaks token validation: NTP on all hosts.

## Don'ts
- Don't use implicit flow.
- Don't expose the admin console publicly.
