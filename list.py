print('\nContoh ke-1 list di python')
shopping_cart = [
    "laptop",
    "smartphone",
    "headphones",
    "backpack"
]
print(shopping_cart)


print('\nContoh ke-2 list di python')
last_calls = ["Mom", "Dave", "Lawyer"]
print(last_calls[0])
print(last_calls[1])

print('\nContoh ke-3 list di python')
nums = [8, 6, 19]
nums[0] = 1
nums[1] = 2
nums[2] = 3
print(nums)

print('\nContoh ke-4 list di python')
words = ["rise", "sun", "glasses"]
print(words[1] + words[0])

print('\nContoh ke-5 list di python')
name = "Sarah"
age = 34
country = "Germany"
info = [name, age, country]

print(info[0])
print(info[1])
print(info[2])

print('\nContoh ke-6 list di python')
products = ["juice", "chocolate", "water"]
user_choice = 1
print(products[user_choice])

print('\nContoh ke-7 list di python')
animal = "Dog"

print(animal[0])
print(animal[1])
print(animal[2])

print('\nContoh ke-8 list di python')
# Strings are immutable
# word = "car"
# word[2] = "t"   # ❌ Error! String tidak bisa diubah langsung

# Lists are mutable
words = ["car", "dog", "bird"]
words[0] = "cat"
print(words)

print('\nContoh ke-9 list di python')
animals = ["cat", "dog", "bird", "cow"]
print(animals[1:3])

print('\nContoh ke-10 list di python')
colors = ['red', 'green', 'blue', 'yellow']
print(colors[2:3])

print('\nContoh ke-11 list di python')
cart = ['lamp', 'candles', 'chair', 'carpet']
print(cart[:3])
'''
🔎 Penjelasan:
cart[:3] artinya ambil semua elemen dari awal list (index 0) sampai sebelum index 3.
Index 0 → 'lamp'
Index 1 → 'candles'
Index 2 → 'chair'
Index 3 tidak diikutkan.
'''
print('\nContoh ke-12 list di python')
cart = ['lamp', 'candles', 'chair', 'carpet']
print(cart[1:])
'''
🔎 Penjelasan:
cart[1:] artinya ambil semua elemen mulai dari index 1 sampai akhir list.
Index 1 → 'candles'
Index 2 → 'chair'
Index 3 → 'carpet'
'''

print('\nContoh ke-13 list di python')
vehicle = 'motorbike'
print(vehicle[:])
# mengambil semua elemen

print('\nContoh ke-14 list di python')
animals = ["cat", "dog", "bird", "cow"]

print(animals[-1])   # Last element
print(animals[-2])   # Second last element
print(animals[-3:])  # Last 3 elements
print(animals[-3:-1])
'''
🔎 Penjelasan hasil:
animals[-1] → elemen terakhir = "cow"
animals[-2] → elemen kedua dari belakang = "bird"
animals[-3:] → ambil 3 elemen terakhir mulai dari index -3 = ["dog", "bird", "cow"]
animals[-3:-1] → ambil dari index -3 sampai sebelum -1 = ["dog", "bird"]
'''

print('\nContoh ke-15 list di python')
c = ['$', '£', '€', '¥']
print(c[1:-1])