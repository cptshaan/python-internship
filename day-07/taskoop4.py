class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary > self.__salary:
            self.__salary = new_salary
            print(f"Salary increased to {self.__salary}")
        else:
            print(f"Invalid attempt: new salary ({new_salary}) must be greater than current ({self.__salary}).")

emp = Employee(50000)
print("Current salary:", emp.get_salary())

# Valid increase
emp.set_salary(60000)
print("Current salary:", emp.get_salary())

# Invalid decrease
emp.set_salary(55000)
print("Current salary:", emp.get_salary())