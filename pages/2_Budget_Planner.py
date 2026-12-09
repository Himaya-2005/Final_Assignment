import streamlit as st

st.title("Budget Planner")

col7, col8 = st.columns(2)
with col7:
    st.subheader("Total Income")
    income_total = st.session_state.transactions[["Transaction Type"] == "Income"].sum()

with col8:
    st.subheader("Total Expenses")
    expense_total = st.session_state.transaction[["Transaction Type"] == "Expense"].sum()

