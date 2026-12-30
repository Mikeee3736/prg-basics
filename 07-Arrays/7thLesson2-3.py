# The data below represents monthly expenses divided into categories and weeks. Write a program that calculates and prints:

# total expenses for each category
# total expenses for each week
# total expenses for a month
# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]
food=0
transport=0
utilities=0
for i in range(0,4):
    food= food+monthly_expenses[i][0]
    transport= transport+ monthly_expenses[i][1]
    utilities= utilities + monthly_expenses[i][2]
print("Food:", food)
print("Transport",transport)
print("Utilities",utilities)

for i in range(len(monthly_expenses)):
    week_total= sum(monthly_expenses[i])
    print(f"Week{i+1}",week_total)

total_expenses=0
for i in range(len(monthly_expenses)):
    weeke= sum(monthly_expenses[i])
    total_expenses= total_expenses+ weeke
print("Total expenses", total_expenses)

