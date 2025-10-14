from pembatas import Pembatas
Pembatas.contoh(1)
class Animal:
    def __init__(self, name):
        self.name = name

    def move(self):
        print("Moving")


# Inherits from Animal class
class Dog(Animal):
    # Specific behavior
    def bark(self):
        print("Woof!")


# Creating an instance
my_dog = Dog("Bob")

# Inherited attribute and behavior
print(my_dog.name)
my_dog.move()

# Specific behavior
my_dog.bark()

Pembatas.contoh(2)
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def move(self):
        print("Moving")

# Child class
class Dog(Animal):
    def __init__(self, name, breed, age):
        # Initialize attributes of the superclass
        super().__init__(name)
        # Additional attributes specific to Dog
        self.breed = breed
        self.age = age

    def bark(self):
        print("Woof!")

# Create an object of Dog
my_dog = Dog("Jax", "Bulldog", 5)

# Inherited attribute
print(my_dog.name)

# Additional attributes
print(my_dog.breed)
print(my_dog.age)

Pembatas.contoh(3)
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    # Generic sound method for any animal
    def sound(self):
        print("Making a sound")


# Child class Dog
class Dog(Animal):
    def __init__(self, name, breed, age):
        super().__init__(name)
        self.breed = breed
        self.age = age

    # Overridden sound method for Dog
    def sound(self):
        print("Woof!")


# Child class Cat
class Cat(Animal):
    def __init__(self, name, breed, age):
        super().__init__(name)
        self.breed = breed
        self.age = age

    # Overridden sound method for Cat
    def sound(self):
        print("Meow!")


# Creating instances
my_dog = Dog("Jax", "Bulldog", 5)
my_cat = Cat("Lily", "Ragdoll", 2)

# Using overridden methods
my_dog.sound()
my_cat.sound()

print(my_dog)
print(my_cat)

Pembatas.contoh(4)
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    # Generic sound method for any animal
    def sound(self):
        print("Making a sound")


# Child class Dog
class Dog(Animal):
    def __init__(self, name, breed, age):
        super().__init__(name)
        self.breed = breed
        self.age = age

    # Overridden sound method for Dog
    def sound(self):
        # Call the sound method from Animal
        super().sound()
        # Additional functionality for Dog
        print("Woof!")


# Creating an instance of Dog
my_dog = Dog("Jax", "Bulldog", 5)

# Calling the overridden sound method
print(my_dog.name, my_dog.breed, my_dog.age)

Pembatas.contoh(5)
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    # Generic sound method for any animal
    def sound(self):
        print("Making a sound")


# Child class Dog
class Dog(Animal):
    def __init__(self, name, breed, age):
        super().__init__(name)
        self.breed = breed
        self.age = age

    # Overridden sound method for Dog
    def sound(self):
        print("Woof!")


# Child class Cat
class Cat(Animal):
    def __init__(self, name, breed, age):
        super().__init__(name)
        self.breed = breed
        self.age = age

    # Overridden sound method for Cat
    def sound(self):
        print("Meow!")


# Creating instances
my_dog = Dog("Jax", "Bulldog", 5)
my_cat = Cat("Lily", "Ragdoll", 2)

# List containing different animal objects
animals = [my_dog, my_cat]

# Loop through each animal and call their sound method
for animal in animals:
    animal.sound()

