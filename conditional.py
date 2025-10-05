print('\nContoh ke-1 Conditional')
#sets the value of age
age = 22
if age >= 18:
    # executed only if customer is over-age
    print("Regular price")
else:
    #executed only if age is less than 18
    print("Discount")

print('\nContoh ke-2 Conditional')

age = 16
if age >= 18:
  print("Regular price")
else:
  print("Discount")

print('\nContoh ke-3 Conditional')

age = 41
if age >= 18:
    print('Regular Price')
else:
    print('Discount')
    
print('\nContoh ke-4 Conditional')

age = 30
if age >= 18:
  print("Regular price")
else:
  print("Discount")
print("Proceed to payment")


print('\nContoh ke-5 Conditional')
age = 32
is_student = True
if age < 18 or is_student:
    print("Discount")
else:
    print("Regular price")

print('\nContoh ke-6 Conditional')
temperature = 36
if temperature > 39:
  print("High temperature")
else:
  print("No fever")
  
print('\nContoh ke-7 Conditional')
age = 75
if age < 18:
    print("Junior discount")
elif age >= 75:
    print("Senior discount")
else:
    print("No discount")
print("Proceed to payment")


print('\nContoh ke-7 Conditional')
age = 16
is_student = True

if age < 18:
    #execute if age is less than 18
    if is_student:
        #execute if under 18 and also a student
        print("20% discount")
    else:
        #execute if under 18 and not a student
        print("10% discount")
else:
    #execute this code customer 18 or over
    print("Regular price")

print('\nContoh ke-8 Conditional')
age = 80
if age < 18: 
  print("Junior discount")
elif age >= 75: 
  print("Senior discount")
print("Proceed to payment")