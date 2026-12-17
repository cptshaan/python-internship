prices = [120, 45, 300, 89, 150, 60, 210, 75, 400, 95]

average = sum(prices) / len(prices)
above_average = [p for p in prices if p > average]

print("Average:", average)
print("Prices above average:", above_average)