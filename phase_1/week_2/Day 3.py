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
