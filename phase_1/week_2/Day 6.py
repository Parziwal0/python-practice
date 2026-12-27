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