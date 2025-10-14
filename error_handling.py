from pembatas import Pembatas

# =================== Python Error/Exception Table ===================
# Exception     | Description                        | Example
# ------------- | ---------------------------------- | ---------------------------
# SyntaxError   | Incorrect syntax                   | print("Hello)
# NameError     | The variable is not defined        | name = "Anna"  
#              |                                    | print(age)
# IndexError    | Out-of-range index                 | student = ["Anna", "Bob"]  
#              |                                    | print(student[3])
# TypeError     | Incorrect type of an argument      | len(5)
# ValueError    | Inappropriate value                | int("hello")
# ===================================================================

Pembatas.contoh(1)
prices = [250, 300, "240", 400]

try:
    # block that may cause an exception
    total = sum(prices)
    print(total)

except TypeError:
    # to perform if there is an exception
    print("Invalid data type")

print("Happy Shopping")

Pembatas.contoh(2)
colors = ["red", "white", "blue"]
try:
    # Index Error
    print(colors[10])

# Wrong Exception
except IndexError:
    # Handling Error
    print("Index diluar jangkauan")
    
print("Happy Monday")

Pembatas.contoh(3)
colors = ["red", "white", "blue"]
try:
    # Index Error
    print(colors[10])

# Wrong Exception
except IndexError:
    # Handling Error
    print("Index diluar jangkauan")

except NameError:
    print("Variable is not defined")
    
print("Happy Monday")

Pembatas.contoh(4)
try:
  print(len(5))
except NameError:
  print("Variable is not defined")
except TypeError:
  print("Not iterable")
  
Pembatas.contoh(5)
colors = ["red", "white", "blue"]
try:
    # Index Error
    print(colors[10])

# Wrong Exception
except:
    # Handling Error
    print("Error")
    
print("Happy Monday")

Pembatas.contoh(6)
price = input()

try:
    price_value = int(price)
except ValueError:
    print("Please enter a number")

Pembatas.contoh(7)
prices = [10, 20, "30", 40]
try:
    print(sum(prices))
except TypeError:
    print("Invalid Type")
finally:
    print("Need Help? Contact Us")
    
Pembatas.contoh(8)
books = ['Harry Potter', 'Dune', 'Emma']
try:
    print(books[5])
except IndexError:
    print("Out of range")
finally:
    print("Happy reading!")
    
Pembatas.contoh(9)
books = ['Harry Potter', 'Dune', 'Emma']
try:
    choice = books[1]
except IndexError:
    print("Out of range")
else:
    print(f"{choice} is great choice!")

Pembatas.contoh(10)
products = ['ball', 'toy', 'paper']
try:
  count = len(products)
except:
 print("Error")
else:
  print("Count of products:", count)
  
Pembatas.contoh(11)
print("Rate from 0 to 10")
rate = 5
if rate > 10 or rate < 0:
    raise print("Rate from 0 to 10")

Pembatas.contoh(12)
try:
  print(3 + "3")
except ValueError:
  print("Cannot add different types")
except TypeError:
  print("Type mismatch error")