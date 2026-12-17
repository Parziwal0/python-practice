#  Strip whitespace from ' hi ' and print the result with quotes visible.

s = ' hi '
print(repr(s.strip()))


#  Convert 'Hello World' to lowercase and uppercase.

s = 'Hello World'
print(s.lower())
print(s.upper())


#  Title-case the sentence 'the quick brown fox'.

s = 'the quick brown fox'
print(s.title())


# Capitalize only the first letter of 'python programming'.

s = 'python programming'
print(s.capitalize())


# Count how many times 'a' appears in 'banana'.

s = 'banana'
print(s.count('a'))


# Find the index of 'na' in 'banana'.

s = 'banana'
print(s.find('na'))


# Check if 'banana' starts with 'ban' and ends with 'na'.

s = 'banana'
print(s.startswith('ban'))
print(s.endswith('na'))


#  Explain the difference between find() and index() on a miss.

"""
s = 'banana'
print(s.find('xyz'))
print(s.index('xyz'))

ans find() returns -1 if the word is not found.
index() gives a ValueError if the word is not found.
"""


# Split '2024-01-15' into year, month, day.

s = '2024-01-15'
year, month, day = s.split('-')
print(year, month, day)


# Split 'a,b,,c' and explain the empty string in the result.

"""
s = 'a,b,,c'
print(s.split(','))

ans Consecutive commas create an empty string between them.
"""


# Split ' a b ' with no argument; explain the result.

"""
s = ' a b '
print(s.split())

ans split() removes extra spaces and separates the words.
"""


# Join ['2024','01','15'] back with hyphens.

parts = ['2024', '01', '15']
print('-'.join(parts))


# Replace all 'l' with 'L' in 'Hello'.

s = 'Hello'
print(s.replace('l', 'L'))


#  Replace only the first 'l' in 'Hello'.

s = 'Hello'
print(s.replace('l', 'L', 1))


#  Check if '42' is all digits.

s = '42'
print(s.isdigit())


# Check if 'abc123' is alphanumeric.

s = 'abc123'
print(s.isalnum())


# Zero-pad '9' to 4 digits.

s = '9'
print(s.zfill(4))


#  Left-justify 'hi' in a width-6 field with dashes.

s = 'hi'
print(s.ljust(6, '-'))


#Center 'hi' in a width-8 field with dots.

s = 'hi'
print(s.center(8, '.'))


#Strip only 'x' characters from 'xxhixx'.

s = 'xxhixx'
print(s.strip('x'))


# Booleans

# Show True is a subtype of int with isinstance().

print(isinstance(True, int))


# Compute True + True + False.

print(True + True + False)


#  Use a chained comparison to check 0 < x < 100.

x = 50
print(0 < x < 100)


# List all 9 falsy values in Python.

falsy_values = [0, 0.0, 0j, '', [], (), {}, set(), None]
print([bool(v) for v in falsy_values])

"""
ans The 9 falsy values are:
0, 0.0, 0j, '', [], (), {}, set(), None
"""


# Explain why bool('False') is True.

"""
print(bool('False'))

ans Any non-empty string is True in Python.
"""


# Predict type(5 == 5).

print(type(5 == 5))

# ans <class 'bool'>


# Count how many values in [3,-1,0,'',None,'x'] are truthy.

values = [3, -1, 0, '', None, 'x']
truthy_count = sum(bool(v) for v in values)
print(truthy_count)


# Write a chained comparison for a valid percentage (0-100).

badrinath_percentage = 85
print(0 <= badrinath_percentage <= 100)