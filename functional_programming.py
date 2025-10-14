from pembatas import Pembatas
Pembatas.contoh(1)

def welcome(name):
    return "welcome " + name

greet = welcome("Izar")

Pembatas.contoh(2)
def shout(text):  
    return text.upper()
yell = shout
print(yell("Hello"))

Pembatas.contoh(3)
def welcome(name):
    return "welcome " + name

def process_user(name, func):
    return func(name)

print(process_user("Izar", welcome))

Pembatas.contoh(4)
def welcome(name):
    return "Welcome, " + name

def bye(name):
    return "Goodbye, " + name

def process_user(name, func):
    return func(name)

print(process_user("Alice", welcome))
print(process_user("Bob", bye))

Pembatas.contoh(5)
products = ['pen', 'pencil', 'paper']
def add_item(products, item):
    products.append(item)