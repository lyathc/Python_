# Challenge: The Vowel Counter
# Write a Python program that asks the user for a word (or a short sentence),
# loops through every character using a for loop, and counts how many vowels
# (a, e, i, o, u) are inside it.
#
# Requirements:
# 1. Use input() to ask the user to type a word.
# 2. Create a counter variable starting at 0 (e.g., vowel_count = 0).
# 3. Use a for loop to check each character in the string.
# 4. Inside the loop, use an if statement to check if the character is a vowel.
#    If it is, add 1 to your counter.
# 5. Print the final count after the loop finishes.


#Answer

word = input("Type a word: ").lower()
vowels = "aeiou"
count = 0 

for x in word:                     #x is just a temporary nickname. so if x is in the input() of word
    if x in vowels:                #This check the letter in the x with the vowels
        count = count + 1               

print("I found", count, "vowels in", word)