"""Low-stock alerts (WBS 1.3.4, board item: Low-Stock Alerts).

Thresholds follow the store's own stock statuses in the source data:
0 = out of stock, 1-5 = critical (YETERSİZ STOK), 6-25 = low (STOK AZ), above 25 = sufficient (YETERLİ STOK).
Thresholds are configurable and stored in the settings table.
"""

DEFAULTS = {"critical_threshold": 5, "low_threshold": 25}


def get_thresholds(conn):
    values = dict(DEFAULTS)
    for row in conn.execute("SELECT key, value FROM settings WHERE key IN ('critical_threshold', 'low_threshold')"):
        values[row["key"]] = int(row["value"])
    return values


def set_thresholds(conn, critical, low):
    critical, low = int(critical), int(low)
    if critical < 0 or low <= critical:
        raise ValueError("Thresholds must satisfy 0 <= critical < low")
    conn.executemany("INSERT OR REPLACE INTO settings(key, value) VALUES (?, ?)",
                     [("critical_threshold", str(critical)), ("low_threshold", str(low))])
    conn.commit()


def stock_status(quantity, critical, low):
    if quantity <= 0:
        return "OUT OF STOCK"
    if quantity <= critical:
        return "CRITICAL"
    if quantity <= low:
        return "LOW"
    return "OK"


def alerts(conn):
    t = get_thresholds(conn)
    rows = conn.execute("SELECT stock_code, name, color, quantity, shelf_code FROM products "
                        "WHERE quantity <= ? ORDER BY quantity, name", (t["low_threshold"],)).fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["status"] = stock_status(d["quantity"], t["critical_threshold"], t["low_threshold"])
        out.append(d)
    return out
