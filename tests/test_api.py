import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
import app
def test_checkout_ledger_balanced(tmp_path=None):
    app.init()
    r = app.checkout([{"product_id": "p0001", "qty": 2}])
    assert r["ledger_balanced"] and r["total_cents"] > 0
    c = app.db()
    d, cr = c.execute("SELECT SUM(debit_cents), SUM(credit_cents) FROM ledger_entries WHERE order_id=?", (r["order_id"],)).fetchone()
    assert d == cr == r["total_cents"]
