#!/usr/bin/env python3
"""Admin/internal-tool backbone: RBAC, tamper-evident audit log, multi-tenant scoping, and a tiny JSON CRUD API that
Appsmith/ToolJet/Refine/React Admin can point at. stdlib + sqlite.

usage: admin.py --db F serve [--port 8765]          (auth: header X-User: <user>, users/roles in table `users`)
       admin.py --db F seed FILE.json | audit-verify | selftest
API:   GET /api/<resource>  POST /api/<resource>  GET /api/<resource>/<id>  GET /api/<resource>.csv  GET /health
Every row carries tenant_id; a user only ever sees its own tenant (the filter is added server-side, never from the client).
"""
import argparse, csv, hashlib, io, json, os, sqlite3, sys, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROLES = {"viewer": {"read"}, "editor": {"read", "write"}, "admin": {"read", "write", "export", "admin"}}
RESOURCES = ("customers", "tickets", "orders")


def db(path):
    c = sqlite3.connect(path, check_same_thread=False)
    c.executescript("""create table if not exists users(name text primary key, tenant_id text, role text);
    create table if not exists records(id integer primary key, tenant_id text, resource text, data text, created real);
    create table if not exists audit(id integer primary key, ts real, actor text, tenant_id text, action text, target text, prev text, hash text);""")
    return c


def can(role, perm):
    return perm in ROLES.get(role, set())


def audit(c, actor, tenant, action, target):
    prev = (c.execute("select hash from audit order by id desc limit 1").fetchone() or ("genesis",))[0]
    ts = round(time.time(), 3)
    hsh = hashlib.sha256(json.dumps([prev, ts, actor, tenant, action, target]).encode()).hexdigest()
    c.execute("insert into audit(ts,actor,tenant_id,action,target,prev,hash) values(?,?,?,?,?,?,?)", (ts, actor, tenant, action, target, prev, hsh))
    c.commit()


def audit_verify(c):
    prev = "genesis"
    for i, ts, actor, tenant, action, target, p, hsh in c.execute("select id,ts,actor,tenant_id,action,target,prev,hash from audit order by id"):
        if p != prev or hashlib.sha256(json.dumps([prev, ts, actor, tenant, action, target]).encode()).hexdigest() != hsh:
            return False, i
        prev = hsh
    return True, None


class H(BaseHTTPRequestHandler):
    c = None

    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b))); self.end_headers()
        self.wfile.write(b)

    def who(self):
        r = self.c.execute("select name, tenant_id, role from users where name=?", (self.headers.get("X-User", ""),)).fetchone()
        return r

    def route(self):
        p = self.path.split("?")[0].strip("/").split("/")
        if len(p) < 2 or p[0] != "api":
            return None, None, None
        res, csvx = p[1], False
        if res.endswith(".csv"):
            res, csvx = res[:-4], True
        return (res if res in RESOURCES else None), (int(p[2]) if len(p) > 2 and p[2].isdigit() else None), csvx

    def do_GET(self):
        if self.path == "/health":
            return self.send(200, {"ok": True})
        u = self.who()
        if not u:
            return self.send(401, {"error": "unknown user"})
        res, rid, csvx = self.route()
        if not res:
            return self.send(404, {"error": "no such resource"})
        perm = "export" if csvx else "read"
        if not can(u[2], perm):
            audit(self.c, u[0], u[1], "denied:" + perm, res)
            return self.send(403, {"error": "forbidden"})
        q, args = "select id, data from records where tenant_id=? and resource=?", [u[1], res]
        if rid:
            q += " and id=?"; args.append(rid)
        rows = [dict(json.loads(d), id=i) for i, d in self.c.execute(q + " order by id", args)]
        if rid and not rows:
            return self.send(404, {"error": "not found"})
        if csvx:
            audit(self.c, u[0], u[1], "export", res)
            keys = sorted({k for r in rows for k in r})
            b = io.StringIO(); w = csv.DictWriter(b, fieldnames=keys); w.writeheader(); w.writerows(rows)
            return self.send(200, b.getvalue().encode(), "text/csv")
        return self.send(200, rows[0] if rid else rows)

    def do_POST(self):
        u = self.who()
        if not u:
            return self.send(401, {"error": "unknown user"})
        res, _, _ = self.route()
        if not res:
            return self.send(404, {"error": "no such resource"})
        if not can(u[2], "write"):
            audit(self.c, u[0], u[1], "denied:write", res)
            return self.send(403, {"error": "forbidden"})
        data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        data.pop("tenant_id", None)  # never trust client tenant
        rid = self.c.execute("insert into records(tenant_id,resource,data,created) values(?,?,?,?)", (u[1], res, json.dumps(data), time.time())).lastrowid
        self.c.commit()
        audit(self.c, u[0], u[1], "create", "%s/%d" % (res, rid))
        return self.send(201, dict(data, id=rid))


def serve(c, port):
    H.c = c
    s = ThreadingHTTPServer(("127.0.0.1", port), H)
    return s


def call(port, method, path, user, body=None):
    req = urllib.request.Request("http://127.0.0.1:%d%s" % (port, path), method=method, headers={"X-User": user, "Content-Type": "application/json"},
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def seed(c, spec):
    for u in spec["users"]:
        c.execute("insert or replace into users values(?,?,?)", (u["name"], u["tenant"], u["role"]))
    c.commit()


def selftest(path, fx):
    if os.path.exists(path):
        os.remove(path)
    c = db(path)
    seed(c, json.load(open(os.path.join(fx, "users.json"))))
    s = serve(c, 0); port = s.server_address[1]
    threading.Thread(target=s.serve_forever, daemon=True).start()
    assert call(port, "GET", "/health", "")[0] == 200
    st, b = call(port, "POST", "/api/customers", "ana-editor", {"name": "Rivers Bakery", "tenant_id": "acme"})
    assert st == 201, (st, b)
    call(port, "POST", "/api/customers", "ana-editor", {"name": "Moss Labs"})
    call(port, "POST", "/api/customers", "zed-admin", {"name": "Other tenant row"})
    st, b = call(port, "GET", "/api/customers", "ana-editor")
    names = [r["name"] for r in json.loads(b)]
    assert names == ["Rivers Bakery", "Moss Labs"], names  # tenant isolation, client tenant_id ignored
    assert call(port, "POST", "/api/customers", "vic-viewer", {"name": "x"})[0] == 403
    assert call(port, "GET", "/api/customers.csv", "ana-editor")[0] == 403
    st, b = call(port, "GET", "/api/customers.csv", "tia-admin")
    assert st == 200 and "Rivers Bakery" in b and "Other tenant row" not in b, b
    assert call(port, "GET", "/api/customers/3", "ana-editor")[0] == 404
    s.shutdown()
    ok, bad = audit_verify(c)
    assert ok
    c.execute("update audit set target='tampered' where id=2"); c.commit()
    assert audit_verify(c) == (False, 2)
    print("records_seen=%d audit_rows=%d tamper_detected_at=2" % (len(names), c.execute("select count(*) from audit").fetchone()[0]))
    print("RESULT OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="admin.db"); ap.add_argument("cmd"); ap.add_argument("args", nargs="*")
    ap.add_argument("--port", type=int, default=8765); ap.add_argument("--fixtures", default="outcome/fixtures")
    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest(a.db, a.fixtures)
    c = db(a.db)
    if a.cmd == "seed":
        seed(c, json.load(open(a.args[0]))); print("seeded")
    elif a.cmd == "audit-verify":
        print(json.dumps(audit_verify(c)))
    elif a.cmd == "serve":
        print("listening on 127.0.0.1:%d" % a.port); serve(c, a.port).serve_forever()


if __name__ == "__main__":
    main()
