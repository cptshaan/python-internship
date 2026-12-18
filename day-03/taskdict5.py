class_roster = {
    "Riya": {"marks": [85, 90, 78]},
    "Aman": {"marks": [70, 65, 80]},
    "Sara": {"marks": [92, 88, 95]}
}

for name, info in class_roster.items():
    marks = info["marks"]
    average = sum(marks) / len(marks)
    print(f"{name}: Average = {average:.2f}")