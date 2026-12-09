import streamlit as st
import mat

st.set_page_config(
    page_title="My Expense Tracker",
    layout="wide")


st.text_input("My favourite movie?")
click_me = st.button("Click Me")


col1, col2 = st.columns(2)
with col1:
    income_total = st.session_state.transactions[
        st.session_state.transactions["Transaction Type"] == "Income"]["Amount"].sum()
    st.metric(f"Total Income (€)",income_total)

with col2:
    expense_total = st.session_state.transactions[
        st.session_state.transactions["Transaction Type"] == "Expense"]["Amount"].sum()
    st.metric("Total Expenses (€)",expense_total)

remaining_balance = income_total - expense_total
st.metric("Remaining Balance (€)",remaining_balance)
