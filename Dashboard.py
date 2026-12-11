import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="My Expense Tracker",
    page_icon="💵",
    layout="wide")

try:
    transactions = pd.read_json("transactions.json")
except:
    transactions = pd.DataFrame(columns=["Date","Transaction Type","Category","Amount","Description"])

st.title("📊 Dashboard")

with st.container(border=True):
    col1, col2 = st.columns(2)
    with col1:
        income_total = transactions[transactions["Transaction Type"] == "Income"]["Amount"].sum()
        st.metric(f"Total Income (€)",income_total)

    with col2:
        expense_total = transactions[transactions["Transaction Type"] == "Expense"]["Amount"].sum()
        st.metric("Total Expenses (€)",expense_total)

    remaining_balance = income_total - expense_total
    st.metric("Remaining Balance (€)",remaining_balance)

col3, col4 = st.columns(2)

with col3:
    with st.container (border=True):
        st.subheader("Income Distribution")
        income_data = transactions[transactions["Transaction Type"] == "Income"]
        income_categories = income_data.groupby("Category")["Amount"].sum()

        income_labels = income_categories.index
        income_amounts = income_categories.values
        income_colors = sns.color_palette('pastel')

        fig,ax = plt.subplots()

        plt.pie (income_amounts,
                 labels=income_labels,
                 colors=income_colors,
                 autopct="%1.1f%%",
                 textprops={'fontsize':6})

        st.pyplot(fig)

with col4:
    with st.container(border=True):
        st.subheader("Expense Distribution")
        expense_data = transactions[transactions["Transaction Type"] == "Expense"]
        expense_categories = expense_data.groupby("Category")["Amount"].sum()

        expense_labels = expense_categories.index
        expense_amounts = expense_categories.values
        expense_colors = sns.color_palette('pastel')

        fig,ax = plt.subplots()

        plt.pie (expense_amounts,
                 labels=expense_labels,
                 colors=expense_colors,
                 autopct="%1.1f%%",
                 textprops={'fontsize':6})

        st.pyplot(fig)






