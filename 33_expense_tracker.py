# Problem 33: Expense Tracker
# Monthly expenses are given as a list of (category, amount). Print total spent per category, total overall and the category with highest spending.
# Input [('Food',500),('Fuel',300),('Food',200)]
# Output Food: 700, Fuel: 300, Total: 1000, Highest: Food

expenses = [('Food',500),('Fuel',300),('Food',200)]

category_totals = {}
for category, amount in expenses:
    category_totals[category] = category_totals.get(category, 0) + amount

total = sum(category_totals.values())
highest = max(category_totals, key=category_totals.get)

for category, amount in category_totals.items():
    print(f"{category}: {amount}")
print(f"Total: {total}")
print(f"Highest: {highest}")