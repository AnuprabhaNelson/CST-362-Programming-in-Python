#Check whether a number is 3-digit or not
n = int(input("Enter a number: "))

if 100 <= abs(n) <= 999:
    print("The number is a 3-digit number")
else:
    print("The number is not a 3-digit number")
