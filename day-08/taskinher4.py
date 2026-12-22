class Bird:
    def fly(self):
        print("Bird flaps its wings to fly.")

class Airplane:
    def fly(self):
        print("Airplane flies using jet engines.")

class Drone:
    def fly(self):
        print("Drone flies using propellers.")

def make_it_fly(obj):
    obj.fly()

# Test with all three
make_it_fly(Bird())
make_it_fly(Airplane())
make_it_fly(Drone())