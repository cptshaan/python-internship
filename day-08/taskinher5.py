class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

class SportsCar(Car):
    def __init__(self, brand, model, top_speed):
        super().__init__(brand, model)
        self.top_speed = top_speed

    def display(self):
        print(f"{self.brand} {self.model} can reach {self.top_speed} km/h.")

sc = SportsCar("Ferrari", "488 GTB", 330)
sc.display()