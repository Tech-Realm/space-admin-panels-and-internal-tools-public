#!/usr/bin/env bash
# Boot check for add-sso-with-keycloak: up, wait for health, show URL, (optional) down. Needs docker + a .env with the env NAMES filled.
# Not run by `lp pack check` (it needs a running docker daemon and pulls images); run it by hand and record evidence.
set -euo pipefail
cd "$(dirname "$0")"
docker compose --env-file "${ENV_FILE:-.env}" up -d
for i in $(seq 1 60); do
  if curl -fsS -o /dev/null "http://127.0.0.1:8084/realms/master/.well-known/openid-configuration"; then echo "BOOT OK http://127.0.0.1:8084/realms/master/.well-known/openid-configuration"; break; fi; sleep 5
done
docker compose ps
[ "${DOWN:-0}" = "1" ] && docker compose down || true
