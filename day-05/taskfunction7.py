import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func._name_} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def sum_numbers():
    return sum(range(1, 1000001))

print("Sum:", sum_numbers())