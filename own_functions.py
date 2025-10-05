from pembatas import Pembatas

# function definition
def greet():  # greet is a name
    print("Hello from a function") # ini body
    print("Have a great day") # ini body

# function call
greet()

Pembatas.contoh(1)
# function definition
def personal_greet(name):
    print("Hello", name)
    print("Have a great day")

# function calls
personal_greet("Sarah")
personal_greet("Henry")

Pembatas.contoh(2)
# Define the function
def double(number):
    print(number * 2)

# Call the function
double(6)


Pembatas.contoh(3)
def bmi(weight, height):
    index = weight / (height * height)
    print(index)

bmi(10, 100)

Pembatas.contoh(4)
# Defining function
def bmi(weight, height):
    index = weight / (height * height)
    return index  # sends the return value back

# Calling function and using return value
patient_5 = bmi(61, 1.83)   # stores return value
print("underweight:", patient_5 < 18.5)

# Another call
patient_7 = bmi(75, 1.74)
print("underweight:", patient_7 < 18.5)

Pembatas.contoh(5)
def rect(length, width):
    area = length * width
    perimeter = 2 * length + 2 * width
    return area, perimeter   # 2 values

x, y = rect(50, 100)  # 2 variables
print(x, y)

Pembatas.contoh(6)
def rect(d1, d2):
  area = d1 * d2
  perimeter = 2 * d1 + 2 * d2
  price = 1000 * area
  return area, perimeter, price

test = rect(10, 20)
print(test)

Pembatas.contoh(7)
def rect(d1, d2):
    area = d1 * d2
    perimeter = 2 * d1 + 2 * d2
    return area, perimeter

x, y = rect(10, 22)
print("Area:", x)
print("Perimeter:", y)

Pembatas.contoh(8)
def profitable(d1, d2):
    area = d1 * d2
    invest = area > 700
    return invest, area

buy = profitable(90, 120)
print(buy)
