numbers = [12, 45, 12, 78, 45, 90, 23, 78, 10, 56, 23, 99, 10, 67, 34]

unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)