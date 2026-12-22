def safe_get(lst, index):
    try:
        return lst[index]
    except IndexError:
        print("Error: Index does not exist in the list.")
        return None

print(safe_get([10, 20, 30], 1))   # 20
print(safe_get([10, 20, 30], 10))  # Error message, returns None