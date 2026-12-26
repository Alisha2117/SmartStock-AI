import sqlite3
from contextlib import closing
from utils import ROOT

def changes(product=None, quantity=None):
    with closing(sqlite3.connect(ROOT / "local_stock.sqlite3")) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS stock (sku TEXT PRIMARY KEY, qty INTEGER CHECK(qty>=0))")
        if product is not None:
            if quantity is None:
                db.execute("DELETE FROM stock WHERE sku=?", (product,))
            else:
                db.execute("INSERT OR REPLACE INTO stock VALUES (?,?)", (product, int(quantity)))
        return dict(db.execute("SELECT sku,qty FROM stock"))
