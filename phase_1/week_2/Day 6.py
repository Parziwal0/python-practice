# Check if 'racecar' is a palindrome using slicing 

from itertools import count


word = 'racecar'
print(word == word[::-1])

# Cast '3.14' to a float, then to an int; explain each step

value = '3.14'
float = float(value)  # Step 1: Convert string to float
print(float)
int = int(float)  # Step 2: Convert float to int
print(int)

# Build a table row with aligned columns using format specs

print(f"{'Column 1':<10} {'Column 2':<10} {'Column 3':<10}")

# Check if 'asha_99' is alphanumeric and explain the result 

word = 'asha_99'
print(word.isalnum())

# Write a FizzBuzz check for a single number using ternary chaining
 
x = 15
result = "FizzBuzz" if x % 15 == 0 else "Fizz" if x % 3 == 0 else "Buzz" if x % 5 == 0 else x
print(result)

# Convert 37 to binary, octal, and hex

z = 37
print(bin(37) , oct(37) , hex(37))

# Predict round(7.5) and round(8.5)

"""
round(7.5) is 8
round(8.5) is 9
"""

#  Compute 5 to the power 0.5 and explain the result

print(5**0.5)
"""
so basicaly **0.5 means that it's square root
"""

# Reverse each word in 'Hello World' but keep word order 

n = "hello world"
print(n[::-1])

# Count vowels in 'Consistency AI' (case-insensitive)

i = "COnsistency AI".lower()
print(i.count("a") + i.count("e") + i.count("i") + i.count("o") + i.count("u"))

# Remove all punctuation from 'Hello, World!' and split into words

f = "Hello, World"
print(f.replace("!","").replace(",","").split())

# Remove all punctuation from 'Hello, World!' and split into words

f = "Hello, World!"
print(f.replace("!", "").replace(",", "").split())


# Use a ternary to label a temperature as hot/mild/cold

temp = 25
result = "Hot" if temp > 30 else "Mild" if temp >= 15 else "Cold"
print(result)


# Check if two variables point to the same list using is

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)  # True because both point to the same list
print(a == c)  # True because both lists have the same values
print(a is c)  # False because they are different lists


# Validate a PIN: exactly 4 digits, using isdigit and len

p = input("Enter your PIN: ")
print(len(p) == 4 and p.isdigit())


# Build 'Name: Asha | Age: 25' using an f-string

name = "Asha"
age = 25
print(f"Name: {name} | Age: {age}")


# Compute 2**10 and 10**2; compare

a = 2**10
b = 10**2
print(a, b)
print(a > b)


# Use bitwise AND to check if a number is even

n = 10
print(n & 1 == 0)


# Slice out the year from '15-01-2024' (DD-MM-YYYY)

s = "15-01-2024"
print(s[-4:])


# Combine and/or to validate an age range with an override

age = 16
has_permit = True

print((18 <= age <= 60) or has_permit)


# Title-case a sentence read from input()

sentence = input("Enter a sentence: ")
print(sentence.title())