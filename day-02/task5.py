height_cm = "175"
weight_kg = "68.5"

height_m = int(height_cm) 
weight_kg = float(weight_kg)

BMI = weight_kg / (height_m * height_m)
print(type(height_m))
print(type(weight_kg))
print(BMI)