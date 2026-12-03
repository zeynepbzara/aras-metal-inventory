"""Shelf mapping page for the 36 shelves (board item: Shelf Mapping)."""
import pandas as pd
import streamlit as st

from inventory import catalog, shelves
from inventory.ui import get_conn, require_login

st.set_page_config(page_title="Shelf Mapping", layout="wide")
user = require_login()
conn = get_conn()
st.title("Shelf Mapping (36 shelves)")

overview = pd.DataFrame(shelves.shelf_overview(conn))
st.dataframe(overview, width="stretch", hide_index=True)

shelf = st.selectbox("Show shelf contents", overview["code"])
st.dataframe(pd.DataFrame(shelves.shelf_contents(conn, shelf)), width="stretch", hide_index=True)

if user["role"] == "manager":
    st.subheader("Assign a product to a shelf")
    products = catalog.search_products(conn)
    labels = {f"{p['stock_code']} – {p['name']} (qty {p['quantity']}, now {p['shelf_code'] or '-'})": p["stock_code"] for p in products}
    with st.form("assign"):
        prod = st.selectbox("Product", list(labels))
        target = st.selectbox("Shelf", overview["code"])
        if st.form_submit_button("Assign"):
            try:
                shelves.assign_product(conn, labels[prod], target)
                st.success("Assigned.")
            except shelves.ShelfError as exc:
                st.error(str(exc))
    if st.button("Auto-place all unassigned products"):
        placed, failed = shelves.auto_assign(conn)
        st.success(f"{placed} products placed, {len(failed)} could not be placed.")
