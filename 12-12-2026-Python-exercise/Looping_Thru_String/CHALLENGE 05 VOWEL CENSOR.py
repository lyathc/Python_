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


word = input("Please type a word: ")
vowels = "aeiou"
result = word

for x in word:
    if x in vowels:
        result = result.replace(x,"*")      #Every x in vowels will be replaced by *

print(result)
    