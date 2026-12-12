"""
CHALLENGE (EASY): Cinema Ticket & Combo Checker

1. Ask the user for:
   - Movie name (str)
   - Number of tickets (int)
   - Ticket price in dollars (float)

2. Calculate the ticket total:

3. Check for a free popcorn bonus:
   - If tickets is 4 or more, set bonus to "Free large popcorn!"
   - Otherwise, set bonus to "No free popcorn"

4. Print the movie name, number of tickets, total cost, and bonus message.

SAMPLE RUN:
Movie name: Spider-Man
Number of tickets: 4
Ticket price: 6.50

Movie: Spider-Man
Tickets: 4
Total: $26.0
Bonus: Free large popcorn!
"""

# 1. Get inputs


# 2. Calculate total cost


# 3. Check if tickets >= 4 for the bonus


# 4. Print the result


#ans
a = str(input("Movie name : "))
b = int(input("Numbers of ticket : "))
c = float(input("Ticket price (in USD) : "))

total = b * c

if b >= 4:
    print("Your ticket to",a,"will be",total,"USD, and you also get a Free popcorn!")
else:
    print("Your ticket to",a,"will be",total,"USD, but there is no Free popcorn.")




