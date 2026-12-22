def safe_division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None
    except TypeError:
        print("Error: Both arguments must be numbers.")
        return None

print(safe_division(10, 2))    # 5.0
print(safe_division(10, 0))    # Error: Cannot divide by zero.
print(safe_division(10, "2"))  # Error: Both arguments must be numbers.