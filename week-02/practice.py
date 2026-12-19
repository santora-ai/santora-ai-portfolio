# Week 2 practice - data structures and files
# Shirley Santora - santora-ai-portfolio

daily_sales = {
    "Mon": 1250.50,
    "Tue": 980.00,
    "Wed": 1430.75,
    "Thu": 1105.25,
    "Fri": 1512.00,
}

print(daily_sales["Wed"])
print(daily_sales.get("Sat", 0))

total = sum(daily_sales.values())
print(f"Total: ${total:,.2f}")

prices = {
    "Frames": 10.00, 
    "Cake Stand": 15.00,
    "Cake Tower": 35.00,
    "Ornaments": 5.00,
}

for name, price in prices.items():
    print(f"{name}: ${price:,.2f}")

materials = ["ribbon", "glue", "ribbon", "frames", "glue", "twine"]
unique = set(materials)
print(unique)
print(f"Unique materials: {len(unique)}")
print("ribbon" in unique)

booth = "Frames, Cake Stand, Cake Tower, Ornaments"
storage = "frames, ribbon, glue, twine, ornaments"
booth_set = set(booth.lower().split(", "))
storage_set = set(storage.lower().split(", "))
print(booth_set & storage_set)
print(booth_set - storage_set)  


