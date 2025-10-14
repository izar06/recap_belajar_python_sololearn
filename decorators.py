from pembatas import Pembatas

Pembatas.contoh(1)
def song_name(name):
  return "Song name: " + name
def info(name, func):
  print(func(name))

info("Hallelujah", song_name)

Pembatas.contoh(2)
# outer function
def outer_function():
    print("Hello from the outer function")

    # inner function
    def inner_function():
        print("Hello from the inner function")

    inner_function()

outer_function()

Pembatas.contoh(3)
def greet(name):
    print("Hey", name)

    def account():
        return "Your account is created!"

    message = account()
    return message

print(greet("Bob"))

Pembatas.contoh(4)
def order():
  def prepare():
    return "Your meal is being prepared!"
  status = prepare()
  return status

print(order())

Pembatas.contoh(5)
def greet(name):
    return name

# takes a function as an argument
def uppercase(func):
    # wrapper function to keep the original function code unchanged
    def wrapper(name):
        orig_message = func(name)
        modified_message = orig_message.upper()
        return modified_message
    return wrapper

greet_upper = uppercase(greet)
print(greet_upper('izar'))

Pembatas.contoh(6)
def uppercase(func):
    def wrapper():
        orig_message = func()
        print(orig_message)
        modified_message = orig_message.upper()
        return modified_message
    return wrapper

@uppercase
def greet():
    return "Welcome!"

# Using the decorated function
print(greet())

Pembatas.contoh(7)
def stock_status_decorator(func):
    def wrapper(item):
        result = func(item)
        print(result, ": stock status for", item)
        return result
    return wrapper


@stock_status_decorator
def restock_item(item):
    return "Restocked"


@stock_status_decorator
def sell_item(item):
    return "Sold"


print(restock_item("Laptop"))
print(sell_item("Smartphone"))
