marks = {"Riya": 88, "Aman": 65, "Sara": 91, "Rohit": 74, "Neha": 82}

above_75 = {name: score for name, score in marks.items() if score > 75}
print(above_75)