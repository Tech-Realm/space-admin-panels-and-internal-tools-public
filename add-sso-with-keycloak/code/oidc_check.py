#!/usr/bin/env python3
"""Check an OpenID Connect discovery document (Keycloak/Authentik/any IdP) has what an app needs, per OpenID Connect
Discovery 1.0: issuer, authorization/token/jwks endpoints, response type `code`, S256 PKCE, RS256/ES256 signing.
usage: oidc_check.py FILE_OR_URL [--issuer EXPECTED]"""
import json, sys, urllib.request

src = sys.argv[1]
d = json.load(urllib.request.urlopen(src, timeout=15)) if src.startswith("http") else json.load(open(src))
probs = []
for k in ("issuer", "authorization_endpoint", "token_endpoint", "jwks_uri", "response_types_supported", "id_token_signing_alg_values_supported"):
    if k not in d:
        probs.append("missing " + k)
if "code" not in d.get("response_types_supported", []):
    probs.append("no authorization code flow")
if "S256" not in d.get("code_challenge_methods_supported", []):
    probs.append("no PKCE S256")
if not set(d.get("id_token_signing_alg_values_supported", [])) & {"RS256", "ES256", "EdDSA"}:
    probs.append("no asymmetric id_token signing")
for k in ("authorization_endpoint", "token_endpoint", "jwks_uri"):
    if k in d and not str(d[k]).startswith("https://") and "127.0.0.1" not in str(d[k]) and "localhost" not in str(d[k]):
        probs.append(k + " not https")
if "--issuer" in sys.argv and d.get("issuer") != sys.argv[sys.argv.index("--issuer") + 1]:
    probs.append("issuer mismatch")
for p in probs:
    print("PROBLEM", p)
print("RESULT OK" if not probs else "RESULT FAIL")
sys.exit(1 if probs else 0)
