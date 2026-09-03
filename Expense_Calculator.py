
print("==============================")
print("      EXPENSE CALCULATOR")
print("==============================")


budget = float(input("Enter your budget: $"))

print("\nEnter your expenses:")

food = float(input("Food: $"))
transport = float(input("Transport: $"))
shopping = float(input("Shopping: $"))
entertainment = float(input("Entertainment: $"))
other = float(input("Other: $"))


total_expenses = (
    food
    + transport
    + shopping
    + entertainment
    + other
)

remaining_budget = budget - total_expenses

percentage_spent = (total_expenses / budget) * 100


print("\n==============================")
print("           RESULTS")
print("==============================")

print(f"Budget:          ${budget:.2f}")
print(f"Total Expenses:  ${total_expenses:.2f}")
print(f"Remaining:       ${remaining_budget:.2f}")
print(f"Budget Used:     {percentage_spent:.1f}%")


print("\n------------------------------")

if remaining_budget > 0:
    print("You are within your budget! 👍")

elif remaining_budget == 0:
    print("You used your entire budget! ⚠️")

else:
    print("You are over your budget! ⚠️")
    print(f"Amount over budget: ${abs(remaining_budget):.2f}")

print("==============================")
print("        THANK YOU!")
print("==============================")