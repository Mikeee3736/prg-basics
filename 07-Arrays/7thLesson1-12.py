# Monthly expenses and their corresponding expense categories are included in the arrays below. Write a program that calculates which expense category was the most expensive.

categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]
i=0
j=0
max= expenses[0]
while i< len(expenses):
    if expenses[i]> max:
        max= expenses[i]
        j=i
    i=i+1
print(f"The {categories[j]} was the most expensive")

