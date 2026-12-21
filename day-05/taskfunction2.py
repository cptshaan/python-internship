def apply_discount(price, percent=10):
    discount_amount = price * (percent / 100)
    return price - discount_amount

# Using only price (default 10%)
print("With default discount:", apply_discount(1000))

# Using both, percent passed as keyword argument
print("With custom discount:", apply_discount(1000, percent=20))