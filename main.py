import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os

# Create folders
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("db", exist_ok=True)

print("\n===== PERSONAL EXPENSE TRACKER =====\n")

# Load Dataset
df = pd.read_csv("data/expenses.csv")

print("\nEXPENSE DATA:\n")
print(df.head())

# Data Cleaning
df.dropna(inplace=True)

# Convert Date
df['date'] = pd.to_datetime(df['date'])

# Save to SQLite
conn = sqlite3.connect("db/expenses.db")

df.to_sql("expenses", conn, if_exists="replace", index=False)

# Category-wise Analysis
category_expense = df.groupby('category')['amount'].sum()

print("\nCATEGORY-WISE EXPENSE:\n")
print(category_expense)

# Monthly Analysis
df['month'] = df['date'].dt.to_period('M')

monthly_expense = df.groupby('month')['amount'].sum()

print("\nMONTHLY EXPENSE:\n")
print(monthly_expense)

# Payment Method Analysis
payment_analysis = df.groupby('payment_method')['amount'].sum()

print("\nPAYMENT METHOD ANALYSIS:\n")
print(payment_analysis)

# Highest Spending Category
highest_category = category_expense.idxmax()

print("\nHIGHEST SPENDING CATEGORY:", highest_category)

# Average Daily Spending
avg_daily = df.groupby('date')['amount'].sum().mean()

print("\nAVERAGE DAILY SPENDING:", avg_daily)

# Visualization Style
sns.set_style("darkgrid")

# Category-wise Bar Chart
plt.figure(figsize=(10,6))

bars = plt.bar(category_expense.index, category_expense.values)

plt.title("Category-wise Expense Analysis")

plt.xlabel("Category")

plt.ylabel("Amount")

plt.grid(axis='y', linestyle='--', alpha=0.5)

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + 0.1, yval + 20, yval)

plt.tight_layout()

plt.savefig("images/category_expense_chart.png")

# Monthly Expense Line Chart
plt.figure(figsize=(10,6))

plt.plot(monthly_expense.index.astype(str), monthly_expense.values, marker='o')

plt.title("Monthly Expense Trend")

plt.xlabel("Month")

plt.ylabel("Expense")

plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()

plt.savefig("images/monthly_expense_chart.png")

# Payment Method Pie Chart
plt.figure(figsize=(8,8))

plt.pie(
    payment_analysis.values,
    labels=payment_analysis.index,
    autopct='%1.1f%%'
)

plt.title("Payment Method Distribution")

plt.tight_layout()

plt.savefig("images/payment_method_chart.png")

# Daily Spending Trend
daily_expense = df.groupby('date')['amount'].sum()

plt.figure(figsize=(12,6))

plt.plot(daily_expense.index, daily_expense.values)

plt.title("Daily Spending Trend")

plt.xlabel("Date")

plt.ylabel("Expense")

plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()

plt.savefig("images/daily_spending_chart.png")

# Save Summary Report
summary = {
    "Highest Spending Category": [highest_category],
    "Average Daily Spending": [avg_daily],
    "Total Spending": [df['amount'].sum()]
}

summary_df = pd.DataFrame(summary)

summary_df.to_csv("outputs/expense_summary.csv", index=False)

# Generate Text Report
with open("reports/final_report.txt", "w") as f:

    f.write("===== PERSONAL EXPENSE TRACKER REPORT =====\n\n")

    f.write(f"Highest Spending Category: {highest_category}\n")

    f.write(f"Average Daily Spending: {avg_daily}\n")

    f.write(f"Total Spending: {df['amount'].sum()}\n")

print("\nCharts Generated Successfully!")

print("\nSummary Report Generated!")

print("\nPROJECT COMPLETED 🚀")