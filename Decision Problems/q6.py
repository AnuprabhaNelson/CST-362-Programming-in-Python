#Find the large digit in a two-digit number
n = int(input("Enter a two-digit number: "))

tens = n // 10
ones = n % 10

print("Larger digit:", max(tens, ones))
