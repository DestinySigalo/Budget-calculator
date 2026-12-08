print("Welcome to Destiny's Budget Calculator!")
print("Let's see how much money you can save!")

income = int(float(input("Enter your monthly income: $")))


sections = ["Rent", "Food", "Shopping", "Transportation", "Travel"]

total_costs = 0

for section in sections:
    costs =int(input("Enter " + section + " costs: $"))
    total_costs = total_costs + costs

others = income - total_costs

print("Budget Recap")
print("Total income: $" + str(income))
print("Total costs: $" + str(total_costs))
print("Money left: $" + str(others))

if others <0:
    print("Warning! That's a bit above what you've set aside.")
elif others == 0:
    print("You have reached your spending limit.")
else:
    print("Good job! You are on track with your spending.")
    print("You could save $" + str(others))

print("Thank you for using Destiny's Budget Calculator!")    
