"""Excel data cleansing and import (WBS 1.4.1-1.4.2, board item: Data Preparation).

Reads the store's Excel file, builds one product per stock code, cleans the values and
imports them. Reconciliation rule (AC-7): rows in = imported + skipped (existing) + rejected.
"""
import pandas as pd

COLUMNS = {
    "Stok Kodu": "stock_code",
    "Mal Kodu": "item_code",
    "Mal / Ürün Adı": "name",
    "Ürün Grubu": "product_group",
    "Ürün Rengi / Bitişi": "color",
    "Kaynak Giriş Adedi": "qty_in",
    "Kaynak Çıkış Adedi": "qty_out",
    "Kaynak Mevcut Stok": "quantity",
}


def _clean_text(value):
    if pd.isna(value):
        return None
    text = " ".join(str(value).split())  # trims and removes double spaces
    return text or None


def clean_dataframe(df: pd.DataFrame):
    """Return (clean product table, list of issues found)."""
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    issues = []
    raw = df[list(COLUMNS)].rename(columns=COLUMNS)
    products = raw.drop_duplicates("stock_code", keep="last").copy()
    issues.append(f"{len(df)} order rows -> {len(products)} unique stock codes")

    for col in ("name", "product_group", "color", "item_code"):
        before = products[col].astype(str)
        products[col] = products[col].map(_clean_text)
        changed = (before != products[col].astype(str)).sum()
        if changed:
            issues.append(f"{changed} values trimmed in '{col}'")

    qty = pd.to_numeric(products["quantity"], errors="coerce")
    bad = qty.isna()
    if bad.any():
        # rebuild the stock from in/out counts when the stock cell is not a number
        rebuilt = pd.to_numeric(products["qty_in"], errors="coerce") - pd.to_numeric(products["qty_out"], errors="coerce")
        for code, val in zip(products.loc[bad, "stock_code"], products.loc[bad, "quantity"]):
            issues.append(f"stock code {code}: invalid stock value '{val}' replaced by in - out")
        qty = qty.fillna(rebuilt)
    products["quantity"] = qty
    products["stock_code"] = products["stock_code"].astype(str).str.strip()
    products["item_code"] = products["item_code"].astype(str)
    return products[["stock_code", "item_code", "name", "product_group", "color", "quantity"]], issues


def import_products(conn, products: pd.DataFrame):
    """Insert cleaned products; returns a reconciliation report."""
    report = {"rows_in": len(products), "imported": 0, "skipped_existing": 0, "rejected": []}
    for row in products.itertuples(index=False):
        if row.name is None or pd.isna(row.quantity) or row.quantity < 0:
            report["rejected"].append((row.stock_code, "missing name or invalid quantity"))
            continue
        if conn.execute("SELECT 1 FROM products WHERE stock_code = ?", (row.stock_code,)).fetchone():
            report["skipped_existing"] += 1
            continue
        conn.execute("INSERT INTO products(stock_code, item_code, name, product_group, color, quantity) VALUES (?, ?, ?, ?, ?, ?)",
                     (row.stock_code, row.item_code, row.name, row.product_group, row.color, int(row.quantity)))
        report["imported"] += 1
    conn.commit()
    report["balanced"] = report["rows_in"] == report["imported"] + report["skipped_existing"] + len(report["rejected"])
    return report


def import_excel(conn, path_or_buffer):
    df = pd.read_excel(path_or_buffer)
    products, issues = clean_dataframe(df)
    report = import_products(conn, products)
    report["issues"] = issues
    return report
