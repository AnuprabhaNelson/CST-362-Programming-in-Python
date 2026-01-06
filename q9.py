#Swap 2 numbers without using a temporary variable.
a = int(input("enter no: "))
b = int(input("enter no: "))

a = a + b
b = a - b
a = a - b

print(a)
print(b)
