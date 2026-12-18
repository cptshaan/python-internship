keys = ["name", "age", "city"]
values = ["Riya", 22, "Delhi"]

person = dict(zip(keys, values))
print("Before:", person)

person["role"] = "Developer"
print("After:", person)