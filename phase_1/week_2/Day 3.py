# Explain why s[0]='J' raises a TypeError. 
"""
s = "Hello"
s[0] = 'J'
print(s)

ans we cant change the string which is already exsisting
"""

# Build 'Jello' from 'Hello' without mutating in place. 

s = "Hello"
result = 'J' + s[1:]

print(result)

# Strip whitespace then uppercase a padded string in one chain. 

s = "hello python"
print(s.strip().upper())

# Concatenate first and last name with a space. 

firstname = "badri"
lastname = "nath"
full_name = firstname + "" + lastname

print(full_name)


# Build a 30-character divider line of hyphens. 

x = "-" * 30
print(x)

# Join ['red','green','blue'] with commas. 

c = ['red','green','blue']
j = ",".join(c)
print(j)


# Explain why join() is preferred over += in a loop. 

x = " ".join(c)

# Build a CSV line from a list of field strings. 

c = ['red','green','blue']
j = ",".join(c)
print(j)


# Use += to build 'Python' from 'Py' and 'thon'. 

mess = "py"
mess +="thon"
print(mess)

# Fix 'Score: ' + 90 using str() or an f-string. 

s = 90
print(f"Score: {s}")

# Format 3.14159 to 1 decimal place with an f-string. 

pi = 3.14159
print(f"{pi:.1f}")

# Format 1000000 with thousands separators. 

num = 1000000
print(f"{num:,}")

# Pad the number 7 to 4 digits with leading zeros. 

lead = 7
print(f"{lead:.04d}")

# Format 0.5 as a percentage with no decimals. 

print("{:.0%}".format(0.5))

# Right-align 'hi' in a field of width 10. 

print("{:>10}".format("hi"))

# Reuse the same value twice with .format() by index. 

print("{0} loves {0}".format("Python"))

# Build a % formatted string with %s and %d. 

name = "badri"
age = 13
print("My name is %s and I am %d years old." % (name, age))

# Print a string containing an escaped tab and newline. 

print("Hello\tWorld\nPython")

# Print a Windows path using a raw string. 

print(r"C:\Users\Badri\Documents")

# Print a string containing both single and double quotes. 

print("It's a 'beautiful' day.")

# Explain what \\ produces in a normal string. 

print("C:\\Users\\Bari")

# Build a formatted receipt line: item, qty, price aligned. 

item = "Apple"
qty = 3
price = 10.5
print("{:<10} {:>5} {:>10.2f}".format(item, qty, price))

# Format -5 with a forced + or - sign using :+d. 

print("{:+d}".format(-5))

# Print a raw string that intentionally keeps \n literal. 

print(r"Hello\nWorld")

# Combine an f-string with a nested format spec variable. 

width = 10
number = 42
print(f"{number:>{width}}")
