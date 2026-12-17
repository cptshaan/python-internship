employees = ["Riya", "Aman", "Sara", "Rohit"]
salaries = [45000, 52000, 48000, 60000]

for name, salary in zip(employees, salaries):
    print(f"{name}: ₹{salary}")