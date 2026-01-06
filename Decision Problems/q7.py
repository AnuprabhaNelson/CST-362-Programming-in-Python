#Write a Python program that takes a single character as input from the user and checks if it is
#a vowel or a consonant. If the input is not an alphabetic character, print ”Invalid input.”
ch = input("Enter a single character: ")

if len(ch) != 1 or not ch.isalpha():
    print("Invalid input")
elif ch.lower() in 'aeiou':
    print("Vowel")
else:
    print("Consonant")
