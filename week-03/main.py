from sale import Sale

sales = [
    Sale("Framed print", 10.00, 2),
    Sale("Cake Stand", 15.00, 1),
    Sale("Cake tower", 35.00, 3),
    Sale(  "Ornaments", 5.00, 10)
]

grand = 0 
for s in sales:
    print(f"{s.product} * {s.units_sold} = ${s.total():.2f}")
    grand += s.total()
print(f"Grand total: ${grand:.2f}") 

