def process_order(order):
    try:
        item = order["item"]
        price = order["price"]
    except KeyError as e:
        print(f"Error: Missing required key {e} in order.")
    else:
        print(f"Order processed: Item = {item}, Price = {price}")
    finally:
        print("Processing complete")

# Test cases
process_order({"item": "Notebook", "price": 45})
process_order({"item": "Pen"})  # missing price