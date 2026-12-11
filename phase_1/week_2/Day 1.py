# Round 3.14159 to 3 decimal places

num = 3.14159
print(round(num, 3))


# Round 2500 to the nearest thousand

num = 2500
print(round(num, -3))


# Compare floating-point numbers

print(0.1 + 0.25)
print(0.1 + 0.25 == 0.35)


# Safe float comparison

a = 0.1 + 0.25
b = 0.35

print(abs(a - b) < 1e-9)


# Use divmod()

result = divmod(29, 4)
print(result)


# Find max and min without sorting

numbers = [4, 9, 1, 7]

print(max(numbers))
print(min(numbers))


# Absolute difference between -8 and 5

print(abs(-8 - 5))


# Sum numbers from 1 to 100

total = sum(range(1, 101))
print(total)


# Cast 9.99 to int

num = int(9.99)
print(num)


# Cast -9.99 to int

num = int(-9.99)
print(num)


# Cast string '17' to int

num = int('17')
print(num)
print(type(num))


# Explain int('17.0')

print("int() cannot directly convert a decimal string into an integer.")


# Convert '17.0' to int

num = int(float('17.0'))
print(num)


# Cast True and False to int

print(int(True))
print(int(False))


# Parse '101' as binary

num = int('101', 2)
print(num)


# Cast 7 to float and string

num = 7

print(float(num))
print(str(num))


# Cast a list to string

numbers = [1, 2, 3]
result = str(numbers)
print(result)


# Predict bool() results

print(bool(' '))
print(bool(''))
print(bool([0]))
print(bool([]))


# Use try/except to catch bad input

try:
    age = int(input("Enter your age: "))
    print(age)
except ValueError:
    print("Invalid input. Please enter a whole number.")


# Difference between int() and //

print(int(-7.9))
print(-7.9 // 1)


# Cast 3.999999 to int and round()

num = 3.999999

print(int(num))
print(round(num))


# Read age and double it safely

raw = input("Enter your age: ")

try:
    age = int(raw)
    print("Double your age is ", age * 2)
except ValueError:
    print(raw, " is not a valid whole number.")