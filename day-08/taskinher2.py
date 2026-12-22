class Employee:
    def calculate_salary(self):
        return 30000  # base salary

class Developer(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 15000  # bonus

class Designer(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 10000  # bonus

dev = Developer()
des = Designer()

print("Developer salary:", dev.calculate_salary())
print("Designer salary:", des.calculate_salary())