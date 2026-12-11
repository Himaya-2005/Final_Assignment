import streamlit as st
import pandas as pd


try:
    st.session_state.transactions = pd.read_json("transactions.json",
                                                 convert_dates=False)

except:
    if 'transactions' not in st.session_state:
        st.session_state.transactions = pd.DataFrame(
        columns=['Date','Transaction Type','Category','Amount','Description'])

# Add the title for the page
st.title("💰 Transactions")

# Use of columns
col1, col2 = st.columns(2)

# Income column
with col1:
    # Put the data into a box-format
    with st.container(border=True):
        # Add a subheading
        income_subheading = st.subheader("➕ Add Income")
        # Use of columns
        col3, col4 = st.columns(2)
        # Ask the user for the date,amount, category, and description
        with col3:
            income_date = st.date_input("Date",key="income_date")
        with col4:
            income_amount = st.number_input("Amount (€)",key="income_amount")
        income_category = st.selectbox("Category",
                                   ["Salary and Wages","Rental Income","Interest",
                                    "Gift","Investment","Other"])
        income_description = st.text_input("Description",placeholder="Example: Bonus")

        if st.button("Add Income"):
            if income_amount <= 0:
                st.error("UNFORTUNATELY, TRANSACTION COULD NOT BE ADDED, "
                     "PLEASE CHECK THE ENTERED INFORMATION ⛔")
            elif not income_description:
                st.error("UNFORTUNATELY, TRANSACTION COULD NOT BE ADDED, "
                     "PLEASE CHECK THE ENTERED INFORMATION ⛔")
            else:
                new_income = pd.DataFrame({
                    'Date': [income_date.strftime("%Y-%m-%d")],
                    'Transaction Type': ["Income"],
                    'Category': [income_category],
                    'Amount': [income_amount],
                    'Description': [income_description]})
                st.session_state.transactions = pd.concat([st.session_state.transactions, new_income],
                                                          ignore_index=True)
                st.session_state.transactions.to_json("transactions.json",
                                                      orient = "records")
                st.success("TRANSACTION ADDED ✔")

with ((col2)):
    with st.container (border=True):
        expense_subheading = st.subheader("➖ Add Expense")
        col5, col6 = st.columns(2)
        with col5:
            expense_date = st.date_input("Date",key="expense_date")
        with col6:
            expense_amount = st.number_input("Amount (€)",key="expense_amount")
        expense_category = st.selectbox("Category",
                                    ["Housing","Utilities","Shopping","Insurance",
                                     "Health Care","Entertainment","Transportation",
                                     "Education","Other"])
        expense_description = st.text_input("Description",
                                            placeholder="Example: Groceries from Prisma")

        if st.button("Add Expense"):
            if expense_amount <= 0:
                st.error("UNFORTUNATELY, TRANSACTION COULD NOT BE ADDED, "
                     "PLEASE CHECK THE ENTERED INFORMATION ⛔")
            elif not expense_description:
                st.error("UNFORTUNATELY, TRANSACTION COULD NOT BE ADDED,"
                         "PLEASE CHECK THE ENTERED INFORMATION ⛔")
            else:
                new_expense = pd.DataFrame({
                    'Date': [expense_date.strftime("%Y-%m-%d")],
                    'Transaction Type': ["Expense"],
                    'Category': [expense_category],
                    'Amount': [expense_amount],
                    'Description': [expense_description]})
                st.session_state.transactions = pd.concat(
                    [st.session_state.transactions, new_expense],
                                                          ignore_index=True)
                st.session_state.transactions.to_json("transactions.json",
                                                      orient = "records")
                st.success("TRANSACTION ADDED ✔")

st.divider()

st.subheader("🕒 Recent Transaction History")

st.dataframe(st.session_state.transactions,use_container_width=True)

st.divider()

st.subheader("🗑️ Delete Transactions")

transaction_entries = []

with st.container(border=True):
    for index,row in st.session_state.transactions.iterrows():
        transaction_entry = (f"{row['Date']} - "
                             f"{row['Transaction Type']} - "
                             f"{row['Category']} - "
                             f"€{row['Amount']} - "
                             f"{row['Description']}")
        transaction_entries.append(transaction_entry)

    delete_transaction = st.selectbox("Transactions To Delete",
                                  transaction_entries)

    if st.button("Delete Transaction"):
        delete_index = transaction_entries.index(delete_transaction)
        st.session_state.transactions = (st.session_state.transactions.drop(delete_index))
        st.session_state.transactions.to_json("transactions.json",orient="records")
        st.rerun()










