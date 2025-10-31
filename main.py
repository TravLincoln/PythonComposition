# Aggregation = A relationship where one object contains references to other INDEPENDENT objects
#               "has-a" relationship

# Composition = The composed object directly owns its components, which cannot exist independently
#               "owns-a" relationship


class Engine:
    def __init__(self, horse_power):
        self.horse_power = horse_power

class Wheel:
    def __init__(self, size):
        self.size = size

# Our class car OWNS an Engine and OWNS four wheels
class Car:
    def __init__(self, make, model, horse_power, wheel_size):
        self.make = make
        self.model = model

        # Where composition takes place:
        # Rather than create self.horse_power,
        # we will define an attribute of engine then call the Engine constructor
        # then pass in the horse_power argument
        self.engine = Engine(horse_power)

        # This list comprehension will create four wheels objects
        self.wheels = [Wheel(wheel_size) for wheel in range(4)]

    def display_car(self):
        return f"{self.make} {self.model} {self.engine.horse_power}(hp) {self.wheels[0].size}in"


# With composition, the Engine and Wheels will only exist if the Car exists
car1 = Car("Ford", "Mustang", 550, 18)
car2 = Car("Chevrolet", "Corvette", 670, 19)


print(car2.display_car())