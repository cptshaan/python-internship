students = [("Riya", 88), ("Aman", 95), ("Sara", 72)]

# Sort highest marks first
students.sort(key=lambda x: x[1], reverse=True)
print(students)

# Or with sorted():
# sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
