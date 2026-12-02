"""Stock In/Out transactions (WBS 1.3.3, board item: Stock In/Out Module).

Business rule (AC-3/AC-4): a movement that would make stock negative is rejected
and the stored quantity does not change. Every accepted movement is logged.
"""


class StockError(ValueError):
    pass


def record_movement(conn, stock_code, movement, quantity, username=None, note=None):
    movement = movement.upper()
    if movement not in ("IN", "OUT"):
        raise StockError("Movement must be IN or OUT")
    quantity = int(quantity)
    if quantity <= 0:
        raise StockError("Quantity must be greater than zero")
    row = conn.execute("SELECT quantity FROM products WHERE stock_code = ?", (str(stock_code),)).fetchone()
    if row is None:
        raise StockError(f"Unknown stock code {stock_code}")
    new_qty = row["quantity"] + quantity if movement == "IN" else row["quantity"] - quantity
    if new_qty < 0:
        raise StockError(f"Not enough stock: available {row['quantity']}, requested {quantity}")
    with conn:  # one transaction: quantity update + movement log
        conn.execute("UPDATE products SET quantity = ? WHERE stock_code = ?", (new_qty, str(stock_code)))
        conn.execute("INSERT INTO stock_movements(stock_code, movement, quantity, username, note) VALUES (?, ?, ?, ?, ?)",
                     (str(stock_code), movement, quantity, username, note))
    return new_qty


def movement_history(conn, stock_code=None, limit=200):
    sql = ("SELECT m.created_at, m.stock_code, p.name, m.movement, m.quantity, m.username, m.note "
           "FROM stock_movements m JOIN products p ON p.stock_code = m.stock_code")
    args = []
    if stock_code:
        sql += " WHERE m.stock_code = ?"
        args.append(str(stock_code))
    sql += " ORDER BY m.id DESC LIMIT ?"
    args.append(limit)
    return [dict(r) for r in conn.execute(sql, args).fetchall()]
