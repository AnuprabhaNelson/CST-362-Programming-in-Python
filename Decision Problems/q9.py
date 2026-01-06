#Determine the nature of the solution of the quadratic equation
a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

D = b*b - 4*a*c

if D > 0:
    print("Two distinct real roots")
elif D == 0:
    print("Two equal real roots")
else:
    print("No real roots")
