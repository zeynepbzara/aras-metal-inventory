"""Stock In/Out page (board item: Stock In/Out Module)."""
import pandas as pd
import streamlit as st

from inventory import catalog, stock
from inventory.ui import get_conn, require_login

st.set_page_config(page_title="Stock In / Out", layout="wide")
user = require_login()
conn = get_conn()
st.title("Stock In / Out")

products = catalog.search_products(conn)
if not products:
    st.info("No products yet. Import the Excel file first (Data Import page).")
    st.stop()
labels = {f"{p['stock_code']} – {p['name']} {p['color'] or ''} (stock: {p['quantity']})": p["stock_code"] for p in products}

with st.form("movement", clear_on_submit=True):
    choice = st.selectbox("Product", list(labels))
    c1, c2 = st.columns(2)
    kind = c1.radio("Movement", ["IN", "OUT"], horizontal=True)
    qty = c2.number_input("Quantity", min_value=1, step=1)
    note = st.text_input("Note (optional)")
    if st.form_submit_button("Save movement"):
        try:
            new_qty = stock.record_movement(conn, labels[choice], kind, qty, user["username"], note)
            st.success(f"Saved. New stock: {new_qty}")
        except stock.StockError as exc:
            st.error(str(exc))

st.subheader("Last movements")
st.dataframe(pd.DataFrame(stock.movement_history(conn, limit=50)), width="stretch", hide_index=True)
