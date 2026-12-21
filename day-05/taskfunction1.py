def build_invoice(customer_name, *item_prices, **extra_details):
    total = sum(item_prices)
    print(f"Customer: {customer_name}")
    print(f"Total: {total}")
    print("Extra details:", extra_details)

build_invoice("Riya", 100, 250, 50, discount=10, tax=18)