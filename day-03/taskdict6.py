employees = {"Riya": "HR", "Aman": "IT", "Sara": "Finance", "Rohit": "Marketing"}

# 1. Using pop() without raising an error if name doesn't exist
removed = employees.pop("Aman", None)
print("Removed Aman:", removed)

removed_missing = employees.pop("Unknown", None)
print("Removed Unknown:", removed_missing)  # None, no error

# 2. Using del only if key exists
key_to_delete = "Sara"
if key_to_delete in employees:
    del employees[key_to_delete]
    print(f"Deleted {key_to_delete}")

# Verify non-existent key doesn't crash
missing_key = "Ghost"
if missing_key in employees:
    del employees[missing_key]
else:
    print(f"{missing_key} not found, skipping del")

print("Remaining:", employees)