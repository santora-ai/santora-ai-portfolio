class Sale: 
    """One Sale: a product, its price, and the number of units sold."""
    def __init__(self, product, price, units_sold):
        self.product = product
        self.price = price
        self.units_sold = units_sold

    def total(self):
         return self.price * self.units_sold
    
    def __str__(self):
        return f"{self.product}: ${self.price:,.2f} x {self.units_sold} = ${self.total():,.2f}"
    
def clean_amount(amount):
    """Return a float amount with no commas or dollar signs."""
    return float(amount.strip().replace(",", "").replace("$", ""))

