# Week 2, Session 2 - reading a CSV file
# Shirley Santora - santora-ai-portfolio

import csv

with open("messy_sales.csv", newline="") as f:
    rows = list(csv.DictReader(f))

print(len(rows))
print(rows[0])

#Loop through the rows and print product names 
for row in rows:
    print(row["product"])
