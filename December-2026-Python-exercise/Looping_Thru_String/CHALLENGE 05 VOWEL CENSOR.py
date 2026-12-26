# Challenge: The Vowel Censor
# Write a Python program that asks the user for a word, loops through every
# character, and builds a new version of the word where every vowel
# (a, e, i, o, u) is replaced with a *.
#
# Requirements:
# 1. Use input() to ask the user for a word.
# 2. Create an empty string variable before the loop to hold the new word (e.g., result = "").
# 3. Use a for loop to go through each letter in the word.
# 4. Inside the loop, use if and else:
#    - If the letter (lowercased) is a vowel, add "*" to result.
#    - Else, add the original letter to result.
# 5. Print the final result after the loop finishes.
#
# Example Output:
# Type a word: Banana
# B*n*n*
#
# Hint: Adding to a string works just like adding to count—instead of
# count = count + 1, you can do result = result + "*" (or result = result + letter).

"""
#Previous code
word = input("Please type a word: ")
vowels = "aeiou"
result = word

for vowel_letter in word:
    if vowel_letter in vowels:
        result = result.replace(vowel_letter,"*")      #Every vowel_letter in vowels will be replaced by *

print(result)
"""

"""
+ Results after running "Apple" for the previous code:
- After trying to run "Apple" in the input, the output was "Appl*" instead of "*ppl*" because the letter "A" is not in the vowels string.

"""

"""
+ From my research i found 2 ways to fix this issue:
*Option 1:*
- Add .lower() to the input() function to make sure all output will be in lowercase and the vowels will be replaced correctly.
- so word = input("Please type a word: ").lower()       (Example the user input: "ApPle")
- But the output will be *ppl*

word = input("Please type a word: ").lower()
vowels = "aeiou"
result = word

for vowel_letter in word:
    if vowel_letter in vowels:
        result = result.replace(vowel_letter,"*")      #Every vowel_letter in vowels will be replaced by *

print(result)
"""

"""
*Option 2:*
- Using the if statement, add .lower() to even the input from variable "word" is not a vowel, it will still be shown in uppercase if the user typed it in uppercase.  
- so if we put .lower() behind the variable vowel_letter, every input we type that isn't a vowel will be shown in exactly what the user type if the user typed it in uppercase.
- so if the user input "ApPle"
- the output will be "*pPl*"

"""

word = input("Please type a word: ")
vowels = "aeiou"
result = word

for vowel_letter in word:
    if vowel_letter.lower() in vowels:
        result = result.replace(vowel_letter,"*")      #Every vowel_letter in vowels will be replaced by *

print(result)
