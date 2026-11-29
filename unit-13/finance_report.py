# Financial Report Using Python

import math

# Financial data (in Nigerian Naira)
monthly_income = 850000
monthly_expenses = 425750
investment = 200000

# Calculate financial performance
profit = monthly_income - monthly_expenses
average_income = monthly_income / 30
savings_growth = math.sqrt(investment)

# Built-in functiins
highest_amount = max(monthly_income, monthly_expenses, investment)
lowest_amount = min(monthly_income, monthly_expenses, investment)

# Financial Report
print("===== MONTHLY FINANCIAL REPORT =====")

print(f"Monthly Income: # {monthly_income:,.2f}")
print(f"Monthly Expenses: # {monthly_expenses:,.2f}")
print(f"Monthly profit: # {profit:,.2f}")

print(f"Average Daily Income: # {average_income:,.2f}")

print(f"Investment Square Root: {savings_growth:.2f}")

print(f"Highest Amount: # {highest_amount:,.2f}")
print(f"Lowest Amount: # {lowest_amount:,.2f}")

print("===== END OF REPORT =====")
