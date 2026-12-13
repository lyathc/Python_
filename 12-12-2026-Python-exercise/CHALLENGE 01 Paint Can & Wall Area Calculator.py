"""
CHALLENGE (EASY): Paint Can & Wall Area Calculator

Write a Python program that calculates how much paint is needed for one
rectangular wall.

REQUIREMENTS:
1. Ask for user inputs:
   - Wall width in meters (float)
   - Wall height in meters (float)
   - Number of coats of paint (int)
   - Room or wall label (str, for example: Living Room)

2. Calculate wall area and total painted area:
   - wall_area = width * height
   - total_area = wall_area * coats

3. Estimate paint cans needed:
   - Assume 1 can of paint covers 10.0 square meters.
   - Calculate cans_needed = total_area / 10.0

4. Add a simple check for high coverage:
   - If total_area is greater than or equal to 30.0, set note to
     "Large surface - consider buying 1 extra can."
   - Otherwise, set note to "Standard surface coverage."

5. Print a clean summary showing:
   - The wall label
   - Total painted area (rounded to 2 decimal places)
   - Paint cans needed (rounded to 2 decimal places)
   - The note

SAMPLE RUN:
Wall label: Living Room
Wall width (m): 5
Wall height (m): 3
Number of coats: 2

--- Paint Estimate ---
Wall: Living Room
Total area: 30.0 m^2
Cans needed: 3.0
Note: Large surface - consider buying 1 extra can.
"""

# 1. Get inputs from the user


# 2. Calculate wall area, total area, and cans needed


# 3. Check total area for the note


# 4. Print the summary


# Ans
wall_width = float(input("Wall width : "))
wall_height = float(input("Wal height in meters : "))
coats = int(input("Number of coats of paint :"))
room_label = str(input("Room or wall label :"))

wall_area = wall_width * wall_height
total_area = wall_area * coats

# Assume 1 can covers 10.0 sqm = e
cans_coverage = 10.0

# Calculate cans needed (f)2
cans_needed = total_area / cans_coverage

if total_area >= 30.0:
    print("Large surface - consider buying 1 extra can.")
else:
    print("Standard surface coverage")


print("So the total width is", wall_width, "meters")
print("The Height is", wall_height, "meters")
print("Total coats is ", coats)
print("The room label is", room_label)
print("The wall area is", wall_area, "sqm")
print("The total_area is", total_area, "sqm")
print("The total cans needed is", cans_needed)
