# My Finance Manager

My Finance Manager is a GUI-based application that helps users to manage their daily finances by allowing them to track their income and expenses. It also allows users to plan their budgets and set limits on their monthly budgets. Additionally, the application visually showcases the monthly expenditure distribution and earning distribution using appealing data visualisations which further assists users to understand their expenses.

## Features of the application:
- Present the total income, expenses and the remaining balance
- Display both income and expense distribution using pie charts
- Set a monthly budget
- Add both income and expense transactions
- Demonstrate all the income and expense transactions in a table
- Allow to delete transactions if needed

## Technologies Used:
| Technology | Purpose
|------------|----------|
| Python     | Main Programming Language
| Streamlit  |Graphical User Interface (GUI) Application|
| Pandas     |Data Storage|
| Matplotlib |Data Visualisation|
| Seaborn    |Color Palette For Data Visualisation|
| JSON       |Data Storage|

## Project Structure

```text
Final_Assignment
│
├── Dashboard.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data
│   ├── transactions.json
│   ├── budget.json
│   └── budget_tracker.json
│
├── pages
│   ├── 1_Transactions.py
│   └── 2_Budget_Planner.py
│
└── .streamlit
    └── config.toml
```

## Usage Instructions 

### Dashboard

1. Open the DASHBOARD page
2. Check out the total income, expenses and remaining balance
3. Check out the data visualisations on income and expense distribution
4. Set a monthly budget and save the budget

### Transactions 

1. Open the TRANSACTIONS page
2. Add income and expense transactions with the required details 
3. Then save the transactions
4. View the recent transaction history
5. Delete transactions using the dropdown if needed

### Budget Planner

1. Set monthly budget by entering the required details
2. Click "Add" button to save 
3. View the recent monthly budget entries 
4. Delete any entry if needed by clicking on "🗑️"

## Data Storage

The project relies on JSON files to store the data
- budget_tracker.json - This file stores the monthly budget limit which the user sets in the dashboard 
  page(Dashboard.py)
- transactions.json - This file stores the income and expense transactions from transactions page
  (1_Transactions.py)
- budget.json - This file stores the entries on allocated money for different types of expenditure 
  which the users enters from Budget Planner page(2_Budget_Planner.py)

## Installation Instructions

### Pycharm 

1. git clone https://github.com/Himaya-2005/Final_Assignment.git   # Clone the repository
2. pip install -r requirements.txt   # Install the required the packages
3. streamlit run Dashboard.py        # Run the application using STREAMLIT

### Windows Powershell

1. python -m venv .venv    # Create a virtual environment
2. .venv\Scripts\activate.bat  # Activate the python environment
3. pip install -r requirements.txt   # Install all the required packages
4. python -m streamlit run Dashboard.py    # Run the application in streamlit

## AI use

During the process of creating this project, Microsoft Copilat was used to understand how certain technologies would be 
used in the project and how they can enhance the accuracy of the code. In addition, AI was used to solve coding errors 
in order to successfully operate the application.

## Author 
Himaya Akarsha Saparamadu

This project was created as the final assignment of Software Development Tools and Introduction To Programming courses.