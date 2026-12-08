# Ask the user for a number. Print whether it is even or odd.

num = int(input("Enter a number"))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Ask for two numbers. If the first number is greater than the second, print First number is greater ; otherwise print First number is not greater .

num1 = int(input("Enter the first number"))
num2 = int(input("Enter the second number"))
if num1 > num2:
    print("First number is greater")
else:
    print("First number is not greater")

# Ask the user for exam marks. Print Pass if marks are at least 35; otherwise print Fail .

marks = int(input("Enter your exam marks"))
if marks >= 35:
    print("Pass")
else:
    print("Fail")

# Create a simple login check: ask for a username and compare it with a predefined username. Print Welcome or Invalid username .

username = input("Enter your username")
if username == "admin":
    print("Welcome")
else:
     print("Invalid username")

# Ask the user for their age. Print Adult if the age is 18 or above; otherwise print Minor .

age = int(input("Enter your age"))
if age >= 18:
    print("Adult")
else:
    print("Minor")
# Ask for a number. Print Multiple of 3 if it is divisible by 3; otherwise print Not a multiple of 3.

num = int(input("Enter a number"))
if num % 3 == 0:
    print("Multiple of 3")
else:
    print("Not a multiple of 3")

# Ask for the user's birth year. Assume the current year is 2026. If their age is 18 or more, print Eligible to vote ; otherwise print how many years remain until they are 18.

birthyear = int(input("Enter your birth year"))
currentyear = 2026
age = currentyear - birthyear
if age >= 18:
    print("Eligible to vote")
else:
    yearsleft = 18 - age
    print(f"You have {yearsleft} years left until you are 18.")

# Ask for a temperature in Celsius. Print Above freezing if it is greater than 0; otherwise print At or below freezing . Test with -1, 0 and 1, and explain why 0 lands where it does.
temp = int(input("Enter the temperature in Celsius"))
if temp > 0:
    print("Above freezing") 
else:
    print("At or below freezing")