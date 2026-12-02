"""Product catalog page (board item: Product Catalog)."""
import pandas as pd
import streamlit as st

from inventory import catalog
from inventory.ui import get_conn, require_login

st.set_page_config(page_title="Product Catalog", layout="wide")
user = require_login()
conn = get_conn()
st.title("Product Catalog")

c1, c2 = st.columns([3, 1])
text = c1.text_input("Search by name, stock code or item code")
group = c2.selectbox("Product group", ["All"] + catalog.product_groups(conn))
rows = catalog.search_products(conn, text, None if group == "All" else group)
st.caption(f"{len(rows)} products")
st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)

if user["role"] == "manager":
    st.subheader("Add product")
    with st.form("add_product", clear_on_submit=True):
        a, b, c = st.columns(3)
        code = a.text_input("Stock code (unique)")
        name = b.text_input("Product name")
        item = c.text_input("Item code")
        d, e, f = st.columns(3)
        grp = d.text_input("Product group")
        color = e.text_input("Color / finish")
        qty = f.number_input("Opening quantity", min_value=0, step=1)
        if st.form_submit_button("Save"):
            try:
                catalog.add_product(conn, code, name, item, grp, color, qty)
                st.success(f"Product {code} added.")
            except ValueError as exc:
                st.error(str(exc))
