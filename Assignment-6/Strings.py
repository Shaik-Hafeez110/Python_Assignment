# 1. Creating Strings in Different Ways 
# Write a program to create strings using: 
# • Single quotes (' ') 
# • Double quotes (" ") 
# • Triple quotes (''' ''' or """ """) 
# Print all the strings.

single_quote_string = 'Hello, World!'
double_quote_string = "Hello, World!"
triple_quote_string = '''Hello, World!'''
print(single_quote_string)
print(double_quote_string)
print(triple_quote_string)


# 2. String Concatenation 
# Write a program to concatenate two strings using the + operator.


a = input("Enter the first string: ")
b = input("Enter the second string: ")
print("Concatenated String:", a + b)

# 3. Length of a String 
# Write a program to find the length of a string using a built-in function

print(len(input("Enter a string: ")))


# 4. Extract Substring 
# Write a program to extract a substring from a string using slicing. 

string = input("Enter a string: ")
start = int(input("Enter the start index: "))
end = int(input("Enter the end index: "))
substring = string[start:end]
print("Extracted Substring:", substring)


# 5. Search in String 
# Write a program to: 
# • Find the position of a substring using: 
# o find() 
# o index() 
# • Handle the case when the substring is not found 

string = input("Enter a string: ")
substring = input("Enter a substring to search for: ")
position = string.find(substring)
if position != -1:
    print("Substring found at position (find):", position)
else:
    print("Substring not found (find)")

try:
    position = string.index(substring)
    print("Substring found at position (index):", position)
except ValueError:
    print("Substring not found (index)")



# Write a program to compare two strings using: 
# • == (equality) 
# • != (not equal)


a=input("Enter the first string: ")
b=input("Enter the second string: ")
print("Strings are equal (==):", a == b)
print("Strings are not equal (!=):", a != b)


# 7. startswith() and endswith() 
# Write a program to check whether a string: 
# • Starts with a specific prefix 
# • Ends with a specific suffix 

string = input("Enter a string: ")
prefix = input("Enter a prefix to check: ")
suffix = input("Enter a suffix to check: ")
print("Starts with prefix:", string.startswith(prefix))
print("Ends with suffix:", string.endswith(suffix))


# 8. Lexicographical Comparison 
# Write a program to compare two strings lexicographically (like Java’s compareTo()): 
# • Use comparison operators (<, >) 
# • Print which string is greater or if they are equal 

string1 = input("Enter the first string: ")
string2 = input("Enter the second string: ")
if string1 < string2:
    print(f'"{string1}" is lexicographically smaller than "{string2}"')
elif string1 > string2:
    print(f'"{string1}" is lexicographically greater than "{string2}"')
else:
    print(f'"{string1}" is equal to "{string2}"')


# 9. Trim Whitespaces 
# Write a program to remove leading and trailing spaces using strip(). 


string = input("Enter a string with leading and trailing spaces: ")
print("Trimmed String:", string.strip())


# 10. Replace Characters 
# Write a program to replace a specific character or word in a string using replace(). 


string = input("Enter a string: ")
replace_char = input("Enter the character or word to replace: ")
new_char = input("Enter the new character or word: ")
print("Updated String:", string.replace(replace_char, new_char))


# 11. Split a String 
# Write a program to split a string into a list using split(). 

string = input("Enter a string: ")
print("List of words:", string.split())


# Section 5: Type Conversion 
# 12. Convert Integer to String 
# Write a program to: 
# • Convert an integer to a string using str() 
# • Print both value and type

num = 123
str_num = str(num)
print("Value:", str_num)
print("Type:", type(str_num))


# 14. Pattern Matching using re module 
# Write a program to: 
# • Check if a string matches a given pattern using the re module 
# • Example: Check if a string is a valid email or contains only digits 

import re
# Check if a string is a valid email
email = input("Enter an email address: ")
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
if re.match(email_pattern, email):
    print("Valid email address.")
else:
    print("Invalid email address.")
# Check if a string contains only digits
string = input("Enter a string: ")
if re.match(r'^\d+$', string):
    print("String contains only digits.")
else:
    print("String contains non-digit characters.")



# 15. Count Vowels and Consonants 
# Write a program to count the number of: 
# • Vowels 
# • Consonants 
# in a given string. 


String=input("Enter a string: ")
vowels="aeiouAEIOU"
vowel_count=0
consonant_count=0
for char in String:
    if char.isalpha():
        if char in vowels:
            vowel_count+=1
        else:
            consonant_count+=1
print("Number of vowels:", vowel_count)
print("Number of consonants:", consonant_count)



# 16. Reverse a String 
# Write a program to reverse a string using slicing. 

string = input("Enter a string: ")
reversed_string = string[::-1]
print("Reversed String:", reversed_string)