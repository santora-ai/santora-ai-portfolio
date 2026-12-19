import sys
import csv
from sale import Sale, clean_amount

sales = []
skipped = 0
#remove duplicates
seen = set()
duplicate_sales = 0

with open(sys.argv[1], newline="") as f:
    rows = csv.DictReader(f)
    for row in rows:
        try:
            sale = Sale(
                row["product"].strip(),
                clean_amount(row["amount"]),
                int(row["quantity"]),
            )
            if sale.product == "":
                raise ValueError("Missing product name")
            key = (sale.product, sale.price, sale.units_sold)
            if key in seen:
                duplicate_sales += 1
                continue
            seen.add(key)
            sales.append(sale)
        except ValueError:
            skipped += 1

total = 0
for s in sales:
    print(s)
    total += s.total()

print(f"Clean rows: {len(sales)}")
print(f"Skipped rows: {skipped}")
print(f"Duplicate rows: {duplicate_sales}")


with open(sys.argv[2], "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["product", "price", "units_sold"])
    writer.writeheader()
    for s in sales:
        writer.writerow(
            {"product": s.product, "price": s.price, "units_sold": s.units_sold}
        )


print(f"Clean rows: {len(sales)}")
print(f"Skipped rows: {skipped}")
print(f"Total revenue: ${total:.2f}")
