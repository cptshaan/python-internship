products = {"Laptop": 55000, "Phone": 30000, "Headphones": 2500, "Tablet": 40000}

sorted_products = dict(sorted(products.items(), key=lambda item: item[1], reverse=True))
print(sorted_products)