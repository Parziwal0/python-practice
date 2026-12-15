# Index the first and last character of 'Consistency'.

s = "Consistency"

print(s[0])
print(s[-1])

# Get the 5th character (index 4) of 'Programming'.

s = "Programming"
print(s[4])

# Slice the first 4 characters of 'Consistency'.

s = "Consistency"

print(s[:4])

# Slice the last 3 characters of 'Consistency'.

s = "Consistency"

print(s[:-3])

# Slice everything except the last 2 characters.

s = "Consistency"
print(s[:-2])

# Slice characters from index 2 to 7.

s = "Consistency"
print(s[2:8])

# Get every 2nd character of 'Consistency'.

s = "Consistency"


print(s[::2])

# Reverse the string 'Python' using slicing.

s = "Python"

print(s[::-1])

# Check if 'Consistency' is a palindrome using slicing.

s = "Consistency"
print(s == s[::-1])

# Slice with an out-of-range stop; explain why no error occurs.

s = "Python"

print(s[0:100])

# Extract the middle 3 characters of a 7-character string.

s = "ABCDEFG"
print(s[2:5])

# Get the domain from 'user@email.com' using slicing/find.

s = "user@email.com"

print(s[s.find("@") + 1:])

# Print every 3rd character of 'abcdefghij'.

s = "abcdefghij"
print(s[::3])

# Reverse only the first 5 characters of a string.

s = "Programming"

print(s[:5][::-1] + s[5:])

# Extract the file extension from 'report.pdf'.

s = "report.pdf"
print(s[s.rfind(".") + 1:])

# Slice a string using a negative start and negative stop.

s = "Programming"
print(s[-6:-2])

# Get the first half and second half of an even-length string.

s = "ABCDEFGH"
print(s[:len(s)//2])
print(s[len(s)//2:])

# Predict s[100:200] for a 5-character string s.
s = "Hello"

print(s[100:200])

# Reverse a string in steps of 2 using [::-2].

s = "Python"

print(s[::-2])

# Write a slice that extracts every character except the first and last.

s = "Consistency"

print(s[1:-1])