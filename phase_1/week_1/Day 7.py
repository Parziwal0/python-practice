# Create a variable called temperature . If it is greater than 30, print hot day

temperature = int(input("Enter the temperature: "))
if temperature >= 30:
    print("It's a hot day")

#  Ask the user for their age. If the age is 18 or above, print You are an adult .

Age = int(input("Enter your age: "))
if Age >= 18:
    print("You are an adult")

#Store a number in a variable. If it is greater than 100, print Large number

number = int(input("Enter a number: "))
if number >= 100:
    print(" Large number ")

# Ask the user for a password. If it matches the string python123 , print Access granted

password = str(input("Enter the password: "))
if password == "python123":
    print("Access granted")
else:
    print("Access denied")

# Write an if statement that checks whether a student's marks are at least 35 when the condition is True.
marks = int(input("Enter the student's marks: "))
if marks >= 35:
    print("Pass")

# Ask the user for a number. If it is divisible by 5 (use % ), print Divisible by 5 .

number = int(input("Enter a number: "))
if number % 5 == 0:
    print("Divisible by 5")

# 
