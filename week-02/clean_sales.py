import csv


def clean_amount(amount):
    """Return a float amount with no commas or dollar signs."""
    return float(amount.strip().replace(",", "").replace("$", ""))

clean_rows = []
skipped = 0
total_revenue = 0.0

with open("messy_sales.csv", newline="") as f:
    rows = csv.DictReader(f)
    for row in rows:
        try:
            clean_row = {
                "product": row["product"].strip(),
                "price": clean_amount(row["amount"]),
                "units_sold": int(row["quantity"]),
            }
            if clean_row["product"] == "":
                raise ValueError("Missing product name")

            clean_rows.append(clean_row)
            total_revenue += clean_row["price"] * clean_row["units_sold"]
        except ValueError:
            skipped += 1


with open("tidy_sales.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["product", "price", "units_sold"])
    writer.writeheader()
    writer.writerows(clean_rows )

print(f"Clean rows: {len(clean_rows)}")
print(f"Skipped rows: {skipped}")
print(f"Total revenue: ${total_revenue:.2f}")