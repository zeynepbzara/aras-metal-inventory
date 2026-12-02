"""Product catalog (WBS 1.3.2, board item: Product Catalog)."""


def add_product(conn, stock_code, name, item_code=None, product_group=None, color=None, quantity=0):
    stock_code = str(stock_code).strip()
    name = str(name).strip()
    if not stock_code or not name:
        raise ValueError("Stock code and product name are required")
    if int(quantity) < 0:
        raise ValueError("Quantity cannot be negative")
    if get_product(conn, stock_code):
        raise ValueError(f"Stock code {stock_code} already exists")
    conn.execute(
        "INSERT INTO products(stock_code, item_code, name, product_group, color, quantity) VALUES (?, ?, ?, ?, ?, ?)",
        (stock_code, item_code, name, product_group, color, int(quantity)))
    conn.commit()


def update_product(conn, stock_code, **fields):
    allowed = {"item_code", "name", "product_group", "color"}
    fields = {k: v for k, v in fields.items() if k in allowed}
    if not fields:
        return
    if "name" in fields and not str(fields["name"]).strip():
        raise ValueError("Product name cannot be empty")
    sets = ", ".join(f"{k} = ?" for k in fields)
    conn.execute(f"UPDATE products SET {sets} WHERE stock_code = ?", (*fields.values(), str(stock_code)))
    conn.commit()


def get_product(conn, stock_code):
    row = conn.execute("SELECT * FROM products WHERE stock_code = ?", (str(stock_code).strip(),)).fetchone()
    return dict(row) if row else None


def search_products(conn, text="", product_group=None):
    sql = "SELECT * FROM products WHERE (name LIKE ? OR stock_code LIKE ? OR item_code LIKE ?)"
    like = f"%{text.strip()}%"
    args = [like, like, like]
    if product_group:
        sql += " AND product_group = ?"
        args.append(product_group)
    sql += " ORDER BY name"
    return [dict(r) for r in conn.execute(sql, args).fetchall()]


def product_groups(conn):
    return [r[0] for r in conn.execute(
        "SELECT DISTINCT product_group FROM products WHERE product_group IS NOT NULL ORDER BY 1").fetchall()]
