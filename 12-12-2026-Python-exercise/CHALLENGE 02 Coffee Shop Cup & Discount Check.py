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


#Ans
a = str(input("What drink would you like to order? " ))
b = float(input("Price per cup (in dollars): "))
c = int(input("How many cups would you like?"))

#subtotal = price per cup * cups
subtotal = b * c

if c >= 3:
    d = subtotal - 2
    print("So your",a, "is", d,"USD")
else:
    print("So your",a, "is", subtotal,"USD")




