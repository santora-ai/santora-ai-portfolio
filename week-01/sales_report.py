# Week 1 capstone - sales_report.py
# One script, all five topics: variables, conditionals, loops, functions, strings.

raw_rows = [
    ("Mon", "$1,250.50"),
    ("Tue", "$980.00"),
    ("Wed", "$1,430.75"),
    ("Thu", "$1,105.25"),
    ("Fri", "$1,512.00"),
]

#Clean amount - Functions with return values
def clean_amount(raw_rows):
    """Return a float amount with no commas or dollar signs."""
    return float(raw_rows.replace(",", "").replace("$", ""))
print(clean_amount("$1,250.50"))
print(clean_amount("980.00"))

clean_rows = []
for day, money in raw_rows:
    clean_rows.append((day, clean_amount(money)))
print(clean_rows)

def classify_day(amount, target=1100):
    """Return a string classification of the sales amount."""
    if amount > target:
        return "above target"
    elif amount == target:
        return "target achieved"
    else:
        return "below target"
print(classify_day(1250.50))
print(classify_day(1100))
print(classify_day(980.00))

for number, (day, amount) in enumerate(clean_rows):
    status = classify_day(amount)
    print(f"Day {number + 1} ({day}): ${amount:,.2f} - {status}")

amounts = []
for day, amount in clean_rows:
    amounts.append(amount)
total = sum(amounts)
average = total / len(amounts)
print(f"Total sales: ${total:,.2f}")
print(f"Average sales: ${average:,.2f}")

largest = 0
best_day = ""
for day, amount in clean_rows:
    if amount > largest:
        largest = amount
        best_day = day
print(f"Largest sale of the week: ${largest:,.2f} on {best_day}")

above = 0
for day, amount in clean_rows:
    if amount > 1100:
        above += 1
print(f"Days above target: {above}")    
