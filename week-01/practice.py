# Week 1 practice file - Sessions 3-4 syntax refresh
# Type each example, run it, then do the exercise underneath.

# Topic 1 - Variables and types (example)
store_name = "Wellsville"
day_sales = 1100
total_day_sales = day_sales
weekly_sales = [1250.50, 980.00, 1430.75, 1105.25]
total_weekly_sales = sum(weekly_sales)
average = total_weekly_sales / len(weekly_sales)
print(type(store_name))
print(type(weekly_sales))
print(type(total_weekly_sales))
print(type(total_day_sales))
print(total_weekly_sales, average, total_day_sales)

in_stock = True
units_sold = 100
price_per_unit = 25.99
revenue = units_sold * price_per_unit
print("Revenue:", revenue)
print(type(in_stock), type(units_sold), type(price_per_unit), type(revenue))

#Topic 2 - Conditional statements
if average >= 1200:
    status = "strong week"
elif average >= 1000:
    status = "steady week"
else:
    status = "slow week"
print(status)

target_sales = 1100

if day_sales > target_sales:
    print("Above target!")
elif day_sales == target_sales:
    print("Target achieved!")
else:       
    print("Target not achieved.")

for amount in weekly_sales:
    print(amount)

for index, amount in enumerate(weekly_sales):
    print(f"Day {index + 1}: ${amount:,.2f}")

running = 0
count = 0
while running <= 3000:
    running += weekly_sales[count]
    count += 1
print(f"Passed $3,000 after {count} days with a total of ${running:,.2f}")

largest_sale = 0
# loop over weekly_sales to find the largest sale
for sale in weekly_sales:
    if sale > largest_sale:
        largest_sale = sale
print(f"Largest sale of the week: ${largest_sale:,.2f}")    

# Topic 3 - Functions
def summarize_sales(sales, target=1100):
    total = sum(sales)
    average = total / len(sales)
    print(f"Total sales: ${total:,.2f}")
    print(f"Average sales: ${average:,.2f}")
    print(f"Days above target: {sum(1 for sale in sales if sale > target)} ")

summarize_sales(weekly_sales)
summarize_sales(weekly_sales, target=1200)

#Topic 4 - Functions with return values
def clean_amount(amount):
    """Return a float amount with no commas or dollar signs."""
    return float(amount.replace(",", "").replace("$", ""))
print(clean_amount("$1,250.50"))
print(clean_amount("980.00"))

# Topic 5 - F-strings and string methods
raw = "   Banana, 12, 0.59   "
parts = raw.strip().split(",")
print(parts)
name = parts[0].strip().lower()
print(name)

units = int(parts[1].strip())
price = float(parts[2].strip())
total = units * price
print(f"{name.title()} * {units} = ${total:.2f}")
