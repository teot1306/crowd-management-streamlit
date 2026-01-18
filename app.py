import streamlit as st
from utils import classify_crowd

st.set_page_config(page_title="Crowd Management System")

st.title("👥 Crowd Management System")

crowd = st.slider("Select crowd count", 0, 300, 20)

level, status = classify_crowd(crowd)

st.metric("Crowd Status", status)

if level == "HIGH":
    st.error("Overcrowding Alert!")
elif level == "MEDIUM":
    st.warning("Crowd increasing")
else:
    st.success("Crowd safe")