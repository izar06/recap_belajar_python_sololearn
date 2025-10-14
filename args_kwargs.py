from pembatas import Pembatas
'''
*args dipakai untuk menerima banyak argumen tanpa nama (dalam bentuk tuple),
sedangkan **kwargs dipakai untuk menerima banyak argumen dengan nama (dalam bentuk dictionary yang berisi key dan value).
Keduanya bisa menampung argumen tanpa batas jumlahnya.
'''

'''
| Fitur                       | `*args`                               | `**kwargs`                                     |
| --------------------------- | ------------------------------------- | ---------------------------------------------- |
| Bentuk data di dalam fungsi | **Tuple** (kumpulan nilai tanpa nama) | **Dictionary** (kumpulan pasangan *key:value*) |
| Jenis argumen yang diterima | **Positional arguments** → tanpa nama | **Keyword arguments** → pakai nama (key=value) |
| Contoh pemanggilan          | `f(1, 2, 3)`                          | `f(a=1, b=2, c=3)`                             |
| Contoh isi di dalam fungsi  | `(1, 2, 3)`                           | `{'a': 1, 'b': 2, 'c': 3}`                     |

'''
Pembatas.contoh(1)
def total(x, y, z):
  return x + y + z

jumlah = total(1, 2, 4)
print(jumlah)

Pembatas.contoh(2)
def total(numbers):
    result = 0
    # iterating over the list
    for i in numbers:
        result += i
    return result

nums = [1, 2, 3, 4, 5]

print(total(nums))

Pembatas.contoh(3)
# Ini contoh *args yang membuat function kita dapat menginput parameter dengan bebas dan tanpa batas
def total(*args):
    result = 0
    for arg in args:
        result += arg
    return result

print(total(1, 2, 3, 4, 5))
print(total(1, 2, 3, 4, 5, 6, 7))
print(total(1, 2, 3))

Pembatas.contoh(4)
def display(*words):
  for item in words:
    print(item)
    
print(display("paper", "pen", "pencil"))

Pembatas.contoh(5)
def show_items(category, *items):
    print("Category: " + category)
    for item in items:
        print(item)

show_items("Electronics", "Laptop", "Smartphone", "Tablet")

Pembatas.contoh(6)
# **kwargs is a dictionary
'''
Apa itu **kwargs?
**kwargs artinya fungsi bisa menerima banyak argumen dengan nama (keyword arguments).
Semua argumen itu disimpan dalam bentuk dictionary (dict),
di mana:
key = nama argumen
value = nilai argumen
'''
def display_info(**kwargs):
    # kwargs.items() returns the key:value pairs
    for key, value in kwargs.items():
        print(key, ":", value)

display_info(name="Alice", age=30, city="New York")
