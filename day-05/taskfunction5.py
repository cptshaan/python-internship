from functools import reduce

numbers = [45, 12, 89, 34, 67, 23]

largest = reduce(lambda a, b: a if a > b else b, numbers)
print("Largest:", largest)