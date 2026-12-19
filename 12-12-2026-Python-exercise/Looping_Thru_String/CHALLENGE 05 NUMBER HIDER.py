# Challenge: The Number Hider
# Write a Python program that asks the user for a message containing numbers
# (like a secret code or phone number), loops through every character, and
# hides every digit (0-9) by replacing it with #.
#
# Requirements:
# 1. Use input() to ask the user to type a message.
# 2. Create a string holding all digits: digits = "0123456789".
# 3. Create a result variable before the loop (either result = "" if using
#    if/else, or result = message if using .replace()).
# 4. Use a for loop to check every character in the message. If the character
#    is in digits, replace it with "#".
# 5. Print the final hidden message after the loop finishes.
#
# Example Output:
# Type a message: My pin is 4829
# My pin is ####

word = input("Type a message: ")
num = "0123456789"
result = word

for i in word:                          
    if i in num:
        result = result.replace(i,"#")           # "#" will replace every "i" found in num.   

print(result)






