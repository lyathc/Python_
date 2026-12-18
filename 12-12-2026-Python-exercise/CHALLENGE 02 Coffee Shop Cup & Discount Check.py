"""
CHALLENGE (SIMPLE): Coffee Shop Cup & Discount Check

1. Ask the user for:
   - Drink name (str)
   - Price per cup in dollars (float)
   - Number of cups (int)

2. Calculate:
   - subtotal = price_per_cup * cups

3. Check for a discount:
   - If cups is greater than or equal to 3, subtract $2.00 from subtotal.
   - Otherwise, keep subtotal as is.

4. Print the drink name, number of cups, and final total.
"""

# 1. Get inputs


# 2. Calculate subtotal and apply discount check


# 3. Print result


# Ans
drink_name = input("What drink would you like to order? ")
price_per_cup = float(input("Price per cup (in dollars): "))
cup_amount = int(input("How many cups would you like?"))

# subtotal = price per cup * cups
subtotal = price_per_cup * cup_amount

if cup_amount >= 3:
    discount = subtotal - 2
    print("So your", cup_amount, "cup of", drink_name, "is", discount, "USD")
else:
    print("So your", cup_amount, "cup of", drink_name, "is", subtotal, "USD")
