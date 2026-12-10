"""Excel import page (board item: Data Preparation)."""
import streamlit as st

from inventory import importer, shelves
from inventory.ui import get_conn, require_login

st.set_page_config(page_title="Data Import", layout="wide")
require_login(manager_only=True)
conn = get_conn()
st.title("Data Import (Excel)")
st.write("Upload the store's Excel file. Products are cleaned, imported and reconciled.")

file = st.file_uploader("Excel file", type=["xlsx"])
place = st.checkbox("Place imported products on shelves automatically", value=True)
if file and st.button("Import"):
    report = importer.import_excel(conn, file)
    st.subheader("Cleansing log")
    for line in report["issues"]:
        st.write("•", line)
    st.subheader("Reconciliation")
    st.write(f"Rows in: **{report['rows_in']}** = imported **{report['imported']}** "
             f"+ already existing **{report['skipped_existing']}** + rejected **{len(report['rejected'])}**")
    if report["balanced"]:
        st.success("Balanced ✔")
    else:
        st.error("Not balanced – check the rejected rows")
    if report["rejected"]:
        st.table(report["rejected"])
    if place:
        placed, failed = shelves.auto_assign(conn)
        st.info(f"{placed} products placed on shelves, {len(failed)} could not be placed.")
