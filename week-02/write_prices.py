import csv 

clean = [
    {"product": "Framed print", "price": 10.00,},
    {"product": "Cake stand", "price": 15.00,},
]

with open("prices.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["product", "price"])
    writer.writeheader()
    writer.writerows(clean)

import json

prices = {"framed print": 10.00, "cake stand": 15.00, "cake tower": 35.00, "ornaments": 5.00}

with open("prices.json", "w") as f:
    json.dump(prices, f, indent=2)

with open("prices.json") as f:
    prices = json.load(f)

print(prices["cake tower"])

def clean_amount(text):
    """Return a float amount with no commas or dollar signs."""
    return float(text.replace(",", "").replace("$", ""))

for raw in ["$10.00", "$oops", "$8.50"]:
    try: 
        print(clean_amount(raw))    
    except ValueError:
        print(f"Skipping bad amount: {raw!r}")

    try:
        print(int("two"))
    except ValueError:
        print("That was not a number.")

    print(int("2"))
    