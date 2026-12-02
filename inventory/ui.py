"""Shared Streamlit helpers: one database connection and the login guard."""
import streamlit as st

from inventory import db
from inventory.auth import ensure_default_manager


@st.cache_resource
def get_conn():
    conn = db.connect()
    db.init_db(conn)
    ensure_default_manager(conn)
    return conn


def require_login(manager_only: bool = False):
    """Stop the page unless a user is signed in (and is a manager when required)."""
    user = st.session_state.get("user")
    if not user:
        st.warning("Please sign in on the Home page first.")
        st.stop()
    if manager_only and user["role"] != "manager":
        st.error("Only the store manager can use this page.")
        st.stop()
    st.sidebar.success(f"Signed in as {user['username']} ({user['role']})")
    return user
