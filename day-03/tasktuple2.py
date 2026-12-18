product = ("Notebook", 45, 100)  # name, price, quantity

# Trying to change directly (will raise TypeError: 'tuple' object does not support item assignment)
# product[1] = 50

# Correct way: create a new tuple
updated_product = (product[0], 50, product[2])
print("Original:", product)
print("Updated:", updated_product)