products = [
    {"name": "Cuaderno", "category": "Papelería", "price": 12},
    {"name": "Botella", "category": "Deportes", "price": 25},
    {"name": "Marcadores", "category": "Papelería", "price": 8},
    {"name": "Cuerda de saltar", "category": "Deportes", "price": 15},
]

totals_by_category = {}

for product in products:
    category = product["category"]
    price = product["price"]

    if category not in totals_by_category:
        totals_by_category[category] = 0

    totals_by_category[category] += price

print(totals_by_category)