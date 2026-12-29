item = "coffee"
qty = 3
price = 4.5
name = "  alex  "
salary = 2500.5

print(f"You ordered {qty} {item}.")
print(f"Your total of {qty} {item} would be ${qty * price:.2f}.")
print(f"{name.strip().upper()} earns ${salary:,.2f} per month.")