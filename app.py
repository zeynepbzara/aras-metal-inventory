"""Aras Metal Inventory MVP - Home page with sign-in (board item: User Authentication).

Run with:  streamlit run app.py
"""
import streamlit as st

from inventory.auth import authenticate, create_user
from inventory.ui import get_conn

st.set_page_config(page_title="Aras Metal Inventory", page_icon="📦", layout="wide")
conn = get_conn()

st.title("Aras Metal – Inventory Management")

user = st.session_state.get("user")
if not user:
    st.subheader("Sign in")
    with st.form("login"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.form_submit_button("Sign in"):
            found = authenticate(conn, username, password)
            if found:
                st.session_state["user"] = found
                st.rerun()
            else:
                st.error("Wrong username or password.")
    st.caption("First start: user **admin**, password **aras2026** (change it after the demo).")
    st.stop()

st.success(f"Welcome, {user['username']} ({user['role']}). Use the menu on the left.")
if st.button("Sign out"):
    st.session_state.pop("user")
    st.rerun()

if user["role"] == "manager":
    st.subheader("Add a user")
    with st.form("new_user", clear_on_submit=True):
        c1, c2, c3 = st.columns(3)
        new_name = c1.text_input("Username")
        new_pw = c2.text_input("Password (min. 6 characters)", type="password")
        new_role = c3.selectbox("Role", ["staff", "manager"])
        if st.form_submit_button("Create user"):
            try:
                create_user(conn, new_name, new_pw, new_role)
                st.success(f"User {new_name} created.")
            except Exception as exc:
                st.error(str(exc))
