#Check whether a number is completely divisible by another number
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num2 == 0:
    print("Division by zero is not allowed")
elif num1 % num2 == 0:
    print("Divisible")
else:
    print("Not divisible")
