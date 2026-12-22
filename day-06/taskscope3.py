def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

counter1 = make_counter()
counter2 = make_counter()

# Call counter1 3 times, counter2 1 time
print("Counter 1:", counter1(), counter1(), counter1())  # 1 2 3
print("Counter 2:", counter2())                          # 1

# Prove they don't affect each other
print("Counter 1 again:", counter1())  # 4
print("Counter 2 again:", counter2())  # 2