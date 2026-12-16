# Write a program using match case that simulates a simple calculator.
# Ask the user for two numbers and an operation (+, -, *, /).
# Perform the operation using match case .

num1 = float(input("Enter the First Number: "))
operation = input("Please Choose Operation: +, -, *, / : ")
num2 = float(input("Enter the Second Number: "))

match operation:
    case "+" :
        print("\n" +  str (num1) + " + " + str (num2) + "=", (num1) + (num2), "\n")

    case "-" :
        print("\n" +  str (num1) + " - " + str (num2) + "=", (num1) - (num2), "\n")

    case "*" :
        print("\n" +  str (num1) + " * " + str (num2) + "=", (num1) * (num2), "\n")

    case "/" :
        print("\n" +  str (num1) + " / " + str (num2) + "=", (num1) / (num2), "\n")

print("Thank You for Using This Tool" "\n")