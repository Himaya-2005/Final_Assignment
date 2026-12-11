import streamlit as st
import pandas as pd

st.title("📝 Budget Planner")

st.subheader(" 📅 Monthly Budget")

try:
    st.session_state.budget = pd.read_json("budget.json",
                                                 convert_dates=False)

except:
    if 'budget' not in st.session_state:
        st.session_state.budget = pd.DataFrame(
        columns=['Date of Entry','Category','Allocated Amount','Description'])


budget_date = st.date_input("Date of Entry")
select_category = st.selectbox("Budget Allocated For",
                               ["Housing","Utilities","Shopping","Insurance",
                                     "Health Care","Entertainment","Transportation",
                                     "Education","All Expenses","Other"])
budget_description = st.text_input("Description",
                                   placeholder="Example:- Exam Fees")
allocated_amount = st.number_input("Amount Allocated (€)")

if st.button("Add"):
    if allocated_amount <= 0:
        st.error("Error ⚠️, Please enter a valid amount!!")
    elif not budget_description:
        st.error("Error ⚠️, Please enter the description!!")
    else:
        new_entry = pd.DataFrame({'Date of Entry':[budget_date.strftime("%Y-%m-%d")],
                                  'Category':[select_category],
                                  'Allocated Amount': [allocated_amount],
                                  'Description':[budget_description]})
        st.session_state.budget = pd.concat(
            [st.session_state.budget,new_entry],ignore_index=True)

        st.session_state.budget.to_json("budget.json",
                                        orient="records")
        st.success("Added Successfully!!!")


st.divider()
st.subheader(" ⌨️ Recent Monthly Budget Entries")
for index, row in st.session_state.budget.iterrows():

        col1, col2 = st.columns([4,1])

        with col1:
            with st.container(border=True):
                st.write(f"**{row['Date of Entry']}** - {row['Category']} "
                         f"- €{row['Allocated Amount']} - {row['Description']}")

        with col2:
            if st.button("🗑️", key=f"delete_{index}"):
                st.session_state.budget = st.session_state.budget.drop(index)
                st.session_state.budget.to_json("budget.json",orient="records")
                st.rerun()
