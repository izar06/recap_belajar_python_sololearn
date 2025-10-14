from pembatas import Pembatas
Pembatas.contoh(1)
class Car:
    def __init__(self, model, year, odometer):
        self.model = model
        self.year = year
        self.odometer = odometer

    def describe_car(self):
        print(self.year, self.model)

    def read_odometer(self):
        print("Odometer:", self.odometer, "miles")
    
    def text_car(self):
        print(f'Hallo mobil saya {self.model}, Tahun Mobil Saya {self.year}, Odometer mobil saya {self.odometer}')


my_car = Car('Audi', 2020, 15000)

my_car.describe_car()
my_car.read_odometer()

# changing a value of the attribute
my_car.odometer = 20000

my_car.read_odometer()
my_car.text_car()

Pembatas.contoh(2)
class Car:
    def __init__(self, model, year, odometer):
        self.model = model
        self.year = year
        # Making the odometer attribute 'protected'
        self._odometer = odometer

    def describe_car(self):
        print(self.year, self.model)

    def read_odometer(self):
        print("Odometer:", self._odometer, "miles")


my_car = Car('Audi', 2020, 15000)

my_car.describe_car()
my_car.read_odometer()


Pembatas.contoh(3)
class Car:
    def __init__(self, model, year, odometer):
        self.model = model
        self.year = year
        # Making the odometer attribute 'protected'
        self._odometer = odometer

    def describe_car(self):
        print(self.year, self.model)

    def read_odometer(self):
        print("Odometer:", self._odometer, "miles")


my_car = Car('Audi', 2020, 15000)

# accessing the protected attribute
print(my_car._odometer)

Pembatas.contoh(4)
class Car:
    def __init__(self, model, year, odometer):
        self.model = model
        self.year = year
        # Making the odometer attribute 'private'
        self.__odometer = odometer

    def describe_car(self):
        print(self.year, self.model)

    def read_odometer(self):
        print("Odometer:", self.__odometer, "miles")


my_car = Car('Audi', 2020, 15000)

# accessing using name mangling
print(my_car._Car__odometer)

Pembatas.contoh(5)
class Car:
    def __init__(self, model, year, odometer):
        self.model = model
        self.year = year
        # Making the odometer attribute 'private'
        self.__odometer = odometer

    def _describe_car(self):  # Making the describe_car method 'protected'
        print(self.year, self.model)

    def __read_odometer(self):  # Making the read_odometer method 'private'
        print("Odometer:", self.__odometer, "miles")


my_car = Car('Audi', 2020, 15000)

# accessing protected method
my_car._describe_car()

# error when accessing a private method
my_car._Car__read_odometer()



