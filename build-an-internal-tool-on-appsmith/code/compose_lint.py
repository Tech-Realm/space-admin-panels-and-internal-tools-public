#!/usr/bin/env python3
"""Lint our docker-compose glue for a self-hosted upstream (line-based; no PyYAML needed).
Rules: every image pinned to an explicit tag (not :latest / untagged); environment values are ${VARS} or
non-secret literals (no inline passwords/keys); published ports bind 127.0.0.1 (put Cloudflare Tunnel/Caddy in front);
at least one healthcheck; data in named volumes; restart policy set. Prints RESULT OK or the problems.
usage: compose_lint.py docker-compose.yml [--require-service NAME ...]
"""
import re, sys

SECRETY = re.compile(r"(PASS|PASSWORD|SECRET|KEY|TOKEN)[A-Z_]*\s*[:=]\s*(?!\$\{)\S+", re.I)


def lint(text, required=()):
    probs, services, cur, svc_indent = [], [], None, None
    has_health = has_restart = has_named_vol = False
    in_services = False
    for raw in text.splitlines():
        line = raw.split(" #")[0].rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        ind = len(line) - len(line.lstrip())
        s = line.strip()
        if ind == 0:
            in_services = s.startswith("services:")
            if s.startswith("volumes:"):
                has_named_vol = True
            continue
        if in_services and (svc_indent is None or ind == svc_indent) and s.endswith(":") and " " not in s:
            svc_indent = ind
            cur = s[:-1]
            services.append(cur)
            continue
        m = re.match(r"image:\s*(\S+)", s)
        if m:
            img = m.group(1).strip("'\"")
            tag = img.rsplit(":", 1)[1] if ":" in img.split("/")[-1] else None
            if not tag or tag == "latest":
                probs.append("%s: image %s not pinned" % (cur, img))
        if s.startswith("healthcheck:"):
            has_health = True
        if s.startswith("restart:"):
            has_restart = True
        pm = re.match(r"-\s*['\"]?([\d.]+:)?(\d+):(\d+)", s)
        if pm and cur and "ports" in text and not (pm.group(1) or "").startswith("127.0.0.1"):
            if re.search(r"ports:", text):
                probs.append("%s: port %s not bound to 127.0.0.1" % (cur, s.lstrip("- ")))
        if SECRETY.search(s) and "${" not in s and not s.startswith("image:"):
            probs.append("%s: inline secret-looking env (%s)" % (cur, s.split(":")[0].split("=")[0].lstrip("- ")))
    for r in required:
        if r not in services:
            probs.append("missing service %s" % r)
    if not has_health:
        probs.append("no healthcheck")
    if not has_restart:
        probs.append("no restart policy")
    if not has_named_vol:
        probs.append("no named volumes")
    return services, probs


if __name__ == "__main__":
    a = sys.argv[1:]
    req = a[a.index("--require-service") + 1:] if "--require-service" in a else []
    services, probs = lint(open(a[0]).read(), req)
    print("services:", ", ".join(services))
    for p in probs:
        print("PROBLEM", p)
    print("RESULT OK" if not probs else "RESULT FAIL")
    sys.exit(1 if probs else 0)
