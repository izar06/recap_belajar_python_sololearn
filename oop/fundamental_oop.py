class Car:
    # Initialize attributes
    def __init__(self, brand, color):
        # Assign values to attributes
        self.brand = brand
        self.color = color

# Create an object of the Car class
my_car = Car('Audi', 'yellow')

print(my_car)

class Car:
    # Initialize attributes
    def __init__(self, brand, color):
        # Assign values to attributes
        self.brand = brand
        self.color = color

# Create an object of the Car class
my_car = Car('Audi', 'yellow')

# Display attribute values
print(my_car.brand)
print(my_car.color)


class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def honk(self):
        print("Beep beep!")

my_car = Car('Audi', 'yellow')

my_car.honk()
