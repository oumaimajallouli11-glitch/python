print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
option = int(input("Enter option: "))



if (option in [1,2,3,4]):
    num1 = float(input("Enter first number:"))
    num2 = float(input("Enter second number:"))

    if option == 1:
        print("Result:", num1 + num2)
    elif option == 2:
        print("Result:", num1 - num2)
    elif option ==3:
        print("Result:", num1 * num2)
    elif option == 4:
        print("Result:", num1 / num2)
else:
    print("Invalid option")