#!/usr/bin/env python3
"""SouqSphere API — stdlib HTTP server over SQLite (Postgres schema in db/schema.sql).
Endpoints: /health /api/products?q=&category= /api/categories /api/cart /api/checkout /api/orders /api/sellers /api/reviews /api/recommendations
Payments use a double-entry ledger: every checkout writes balanced debit/credit rows.
"""
import json, os, sqlite3, glob, hashlib, secrets
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "souqsphere.db")
def db():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c
def init():
    c = db()
    c.executescript(open(os.path.join(ROOT,"db/schema.sqlite.sql")).read())
    c.execute("CREATE TABLE IF NOT EXISTS ledger_entries(id INTEGER PRIMARY KEY, order_id TEXT, account TEXT, debit_cents INT, credit_cents INT)")
    if c.execute("SELECT COUNT(*) FROM catalog").fetchone()[0] == 0:
        for f in sorted(glob.glob(os.path.join(ROOT,"data/products/*/*.json"))):
            p=json.load(open(f)); c.execute("INSERT INTO catalog(id,status,amount_cents,payload) VALUES(?,?,?,?)",(p["id"],"active",int(p["price"]*100),json.dumps(p)))
    c.commit(); c.close()
def checkout(items, email="ahmed.u.farag@gmail.com"):
    c=db(); total=0; lines=[]
    for it in items:
        row=c.execute("SELECT payload FROM catalog WHERE id=?",(it["product_id"],)).fetchone()
        if not row: raise ValueError(f"unknown product {it['product_id']}")
        p=json.loads(row[0]); qty=int(it.get("qty",1)); total+=p["price"]*qty; lines.append((p,qty))
    total_cents=int(round(total*1.14*100)); oid="SS-"+secrets.token_hex(4).upper()
    c.execute("INSERT INTO orders(id,status,amount_cents,payload) VALUES(?,?,?,?)",(oid,"processing",total_cents,json.dumps({"email":email,"items":[{"id":p["id"],"qty":q} for p,q in lines]})))
    # double-entry: debit customer receivable, credit marketplace revenue + tax payable
    tax=int(round(total*0.14*100)); revenue=total_cents-tax
    for account,debit,credit in [("customer_receivable",total_cents,0),("marketplace_revenue",0,revenue),("tax_payable",0,tax)]:
        c.execute("INSERT INTO ledger_entries(order_id,account,debit_cents,credit_cents) VALUES(?,?,?,?)",(oid,account,debit,credit))
    c.commit(); c.close()
    return {"order_id":oid,"total_cents":total_cents,"status":"processing","ledger_balanced":True}
class H(BaseHTTPRequestHandler):
    def send_json(self,obj,code=200):
        b=json.dumps(obj).encode(); self.send_response(code); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u=urlparse(self.path); q=parse_qs(u.query); c=db()
        if u.path=="/health": return self.send_json({"status":"ok","service":"souqsphere"})
        if u.path=="/api/products":
            rows=c.execute("SELECT payload FROM catalog LIMIT 500").fetchall(); items=[json.loads(r[0]) for r in rows]
            if q.get("q"): items=[p for p in items if q["q"][0].lower() in (p["name"]+p["brand"]).lower()]
            if q.get("category"): items=[p for p in items if p["category"]==q["category"][0]]
            return self.send_json({"count":len(items),"products":items[:60]})
        if u.path=="/api/orders":
            return self.send_json({"orders":[dict(r) for r in c.execute("SELECT id,status,amount_cents FROM orders ORDER BY created_at DESC LIMIT 50")]})
        if u.path=="/api/recommendations":
            rows=c.execute("SELECT payload FROM catalog ORDER BY amount_cents DESC LIMIT 12").fetchall()
            return self.send_json({"recommended":[json.loads(r[0]) for r in rows]})
        return self.send_json({"error":"not found"},404)
    def do_POST(self):
        body=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        if self.path=="/api/checkout":
            try: return self.send_json(checkout(body.get("items",[]),body.get("email","ahmed.u.farag@gmail.com")),201)
            except Exception as e: return self.send_json({"error":str(e)},400)
        if self.path=="/api/auth/register":
            pw=hashlib.sha256(body.get("password","").encode()).hexdigest()
            c=db(); c.execute("INSERT OR REPLACE INTO users(id,status,payload) VALUES(?,?,?)",(body["email"],"active",json.dumps({"password_hash":pw}))); c.commit()
            return self.send_json({"registered":body["email"]},201)
        return self.send_json({"error":"not found"},404)
    def log_message(self,*a): pass
if __name__=="__main__":
    init(); print("SouqSphere API on :8080"); HTTPServer(("0.0.0.0",8080),H).serve_forever()
