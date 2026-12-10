"""Low-stock alerts page (board item: Low-Stock Alerts)."""
import pandas as pd
import streamlit as st

from inventory import alerts
from inventory.ui import get_conn, require_login

st.set_page_config(page_title="Low-Stock Alerts", layout="wide")
user = require_login()
conn = get_conn()
st.title("Low-Stock Alerts")

t = alerts.get_thresholds(conn)
rows = pd.DataFrame(alerts.alerts(conn))
if rows.empty:
    st.success("No product is below the low-stock threshold.")
else:
    c1, c2, c3 = st.columns(3)
    c1.metric("Out of stock", int((rows["status"] == "OUT OF STOCK").sum()))
    c2.metric(f"Critical (≤ {t['critical_threshold']})", int((rows["status"] == "CRITICAL").sum()))
    c3.metric(f"Low (≤ {t['low_threshold']})", int((rows["status"] == "LOW").sum()))
    st.dataframe(rows, width="stretch", hide_index=True)

if user["role"] == "manager":
    st.subheader("Thresholds")
    with st.form("thresholds"):
        a, b = st.columns(2)
        crit = a.number_input("Critical threshold", min_value=0, value=t["critical_threshold"], step=1)
        low = b.number_input("Low threshold", min_value=1, value=t["low_threshold"], step=1)
        if st.form_submit_button("Save thresholds"):
            try:
                alerts.set_thresholds(conn, crit, low)
                st.success("Saved.")
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
