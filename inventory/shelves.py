"""Shelf mapping for the 36 shelves (WBS 1.3.5, board item: Shelf Mapping).

Rule (AC-5): a product is assigned to exactly one shelf; an assignment that would
put the shelf above its capacity is rejected.
"""


class ShelfError(ValueError):
    pass


def shelf_load(conn, shelf_code):
    return conn.execute("SELECT COALESCE(SUM(quantity), 0) FROM products WHERE shelf_code = ?",
                        (shelf_code,)).fetchone()[0]


def assign_product(conn, stock_code, shelf_code):
    shelf = conn.execute("SELECT capacity FROM shelves WHERE code = ?", (shelf_code,)).fetchone()
    if shelf is None:
        raise ShelfError(f"Unknown shelf {shelf_code}")
    product = conn.execute("SELECT quantity, shelf_code FROM products WHERE stock_code = ?", (str(stock_code),)).fetchone()
    if product is None:
        raise ShelfError(f"Unknown stock code {stock_code}")
    load = shelf_load(conn, shelf_code)
    if product["shelf_code"] == shelf_code:
        load -= product["quantity"]
    if load + product["quantity"] > shelf["capacity"]:
        raise ShelfError(f"Shelf {shelf_code} is full: {load}/{shelf['capacity']} used, product needs {product['quantity']}")
    conn.execute("UPDATE products SET shelf_code = ? WHERE stock_code = ?", (shelf_code, str(stock_code)))
    conn.commit()


def shelf_overview(conn):
    rows = conn.execute(
        "SELECT s.code, s.capacity, COALESCE(SUM(p.quantity), 0) AS used, COUNT(p.stock_code) AS products "
        "FROM shelves s LEFT JOIN products p ON p.shelf_code = s.code GROUP BY s.code ORDER BY s.code").fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["occupancy_pct"] = round(100 * d["used"] / d["capacity"], 1)
        out.append(d)
    return out


def shelf_contents(conn, shelf_code):
    return [dict(r) for r in conn.execute(
        "SELECT stock_code, name, color, quantity FROM products WHERE shelf_code = ? ORDER BY name", (shelf_code,)).fetchall()]


def auto_assign(conn):
    """Place every unassigned product on the least-loaded shelf that still has room (used after import)."""
    placed, failed = 0, []
    products = conn.execute("SELECT stock_code, quantity FROM products WHERE shelf_code IS NULL "
                            "ORDER BY quantity DESC, name").fetchall()
    for p in products:
        candidates = sorted(shelf_overview(conn), key=lambda s: s["used"])
        for shelf in candidates:
            try:
                assign_product(conn, p["stock_code"], shelf["code"])
                placed += 1
                break
            except ShelfError:
                continue
        else:
            failed.append(p["stock_code"])
    return placed, failed
