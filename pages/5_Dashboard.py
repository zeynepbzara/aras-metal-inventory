"""Inventory dashboard (board item: Dashboard)."""
import pandas as pd
import streamlit as st

from inventory import alerts, shelves
from inventory.ui import get_conn, require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()
conn = get_conn()
st.title("Inventory Dashboard")

products = pd.read_sql_query("SELECT * FROM products", conn)
if products.empty:
    st.info("No products yet. Import the Excel file first.")
    st.stop()
alert_rows = alerts.alerts(conn)
overview = pd.DataFrame(shelves.shelf_overview(conn))

c1, c2, c3, c4 = st.columns(4)
c1.metric("Products", len(products))
c2.metric("Units in stock", int(products["quantity"].sum()))
c3.metric("Products needing reorder", len(alert_rows))
c4.metric("Average shelf occupancy", f"{overview['occupancy_pct'].mean():.1f}%")

left, right = st.columns(2)
left.subheader("Units by product group")
left.bar_chart(products.groupby("product_group")["quantity"].sum())
right.subheader("Shelf occupancy (%)")
right.bar_chart(overview.set_index("code")["occupancy_pct"])

st.subheader("Recent stock movements")
moves = pd.read_sql_query("SELECT created_at, stock_code, movement, quantity, username FROM stock_movements ORDER BY id DESC LIMIT 10", conn)
st.dataframe(moves, width="stretch", hide_index=True)
