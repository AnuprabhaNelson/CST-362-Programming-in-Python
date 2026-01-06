#Area and perimeter of a triangle ( p=a+b+c, a=sqrt(s(s-a)s-b)(s-c))

import math

a = float(input("enter no "))
b = float(input("enter no: "))
c = float(input("enter no: "))

p = a + b + c
s = p / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

print(p)
print(area)
