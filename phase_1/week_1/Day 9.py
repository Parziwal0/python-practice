# Ask for marks and display a grade: A for 90 or above, B for 75 to 89, C for 60 to 74, D for 35 to 59, and F below 35

marks = float(input("Enter the marks (0-100) to know the grade: "))

if marks > 100 or marks < 0:
    print("Invalid marks! Please enter marks between 0 and 100.")
else:
    if marks >= 90:
        print("The grade is: A")
    elif marks >= 75:
        print("The grade is: B")
    elif marks >= 60:
        print("The grade is: C")
    elif marks >= 35:
        print("The grade is: D")
    else:
        print("The grade is: F")

# Ask for a number and check if it is positive, negative, or zero

num = float(input("Enter a number to know if it is positive, negative, or zero: "))  
if num > 0:
    print("it is positive")
elif num < 0:
    print("it's negative")
else:
    print("it is zero")

# Ask for a day number from 1 to 7 and print the corresponding weekday. Print Invalid day for other values.

day = int(input("enter the day's number (1-7): "))
if day > 7 or day < 1:
    print("Invalid day plz enter next time a number between 1 and 7")
else:
    if day == 1:
        print("Monday")
    elif day == 2:
        print("Tuesday")
    elif day == 3:
        print("Wednesday")
    elif day == 4:
        print("Thursday")
    elif day == 5:
        print("Friday")
    elif day == 6:
        print("Saturday")
    elif day == 7:
        print("Sunday")

#  Ask for a month number (1 to 12). Print Quarter 1 for months 1 to 3, 2 for 4 to 6, Quarter 3 for 7 to 9 and Quarter 4 for 10 to 12. Print Invalid month otherwise.

month = int(input("Enter the month's number (1-12): "))
if month < 1 or month > 12:
    print("Invalid month! Please enter a number between 1 and 12 next time. ")
else:
    if month <= 3:
        print("Quarter 1")
    elif month <= 6:
        print("Quarter 2")
    elif month <= 9:
        print("Quarter 3")
    else:
        print("Quarter 4")

# Ask for a temperature in Celsius (decimals allowed). Print Freezing below 0, Cold from 0 up to but not including 15, Pleasant from 15 up to but not including 30, and Hot for 30 or above. Test with 0, 14.9, 15, 29.99 and 30.

temp = float(input("Enter the temperature in Celsius: "))
if temp < 0:    
    print("Freezing")   
elif temp < 15:
    print("Cold")
elif temp < 30:
    print("Pleasant")
else:
    print("Hot")