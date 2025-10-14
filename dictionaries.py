from pembatas import Pembatas

Pembatas.contoh(1)
product = {
    "name": "pen",
    "color": "red",
    "price": 79,
    "price": 80
}
print(product)


Pembatas.contoh(2)
car = {
    "brand": "Audi",
    "model": "Q5",
    "year": "2008"
}

print(car["brand"])
print(car["model"])
print(car["year"])

Pembatas.contoh(3)
contact = {
    "name": "John",
    "company": "Google",
}

info_keys = contact.keys()
info_values = contact.values()

print(info_keys)
print(info_values)

Pembatas.contoh(4)
car = {
    "brand": "Audi",
    "model": "Q5"
}

info = car.items()
print(info)


Pembatas.contoh(5)
user = {
    "Name": "Albert",
    "Age": 29
}

user["Age"] = 30
print(user["Age"])
print(user.items())


Pembatas.contoh(6)
user = {
    "Name": "Albert",
    "Age": 29
}

# Argument: Dictionary {"Age": 30}
user.update({"Age": 30})
print(user["Age"])
print(user.items())


Pembatas.contoh(7)
user = {
    "Name": "Albert",
    "Age": 29
}

# Argument: Dictionary {"Age": 30}
user.update({"Age": 30, "Surname": "Jhonson"})
print(user["Age"])
print(user.items())

Pembatas.contoh(8)
car = {
  "Brand": "Ford",
  "Model": "Mustang",
  "Color": "red"
}
car.update({"Color": "blue", "Year": 2018})
print(car)


Pembatas.contoh(9)
car = {
  "Brand": "Ford",
  "Model": "Mustang",
  "Color": "red"
}
# Removing the item with the "color" Key
car.pop("Color")
print(car)

Pembatas.contoh(10)
car = {
  "Brand": "Ford",
  "Model": "Mustang",
  "Color": "red"
}
print("Color" in car)


Pembatas.contoh(11)
car = {
  "Brand": "Ford",
  "Model": "Mustang",
  "Color": "red"
}

for i in car:
    print(i)