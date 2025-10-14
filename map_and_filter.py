from pembatas import Pembatas
# map(function, iterasi/variables yang berisi list atau tuples)


Pembatas.contoh(1)
# List of names in various cases
names = ["alice", "bob", "CHARLIE", "dEborah"]

# Function to capitalize each name
def capitalize(name):
    return name.capitalize()

# Using map() to apply the capitalization to each name
capitalized = map(capitalize, names)

# Converting map object to a list
capitalized = list(capitalized)

print(capitalized)

Pembatas.contoh(2)
prices = [25.99, 14.50, 8.75, 19.95]
def discount(price):
  discounted_price = price * 0.9
  return discounted_price

discounted_prices = list(map(discount, prices))
print(discounted_prices)


Pembatas.contoh(3)
exam_scores = [85, 62, 95, 40, 78]

def is_passing(score):
    return score >= 70

status = list(map(is_passing, exam_scores))

print(status)


Pembatas.contoh(4)
numbers = [1, 2, 3]
doubled = list(map(lambda x: x * 2, numbers))

print(doubled)

Pembatas.contoh(5)
products = ["Table", "Sofa", "Cushion", "Bookshelf", "Vase"]

# Filter produk yang panjang namanya sama dengan 4 karakter
filtered_prod = list(filter(lambda name: len(name) == 4, products))

print(filtered_prod)

Pembatas.contoh(6)
products = {'table': 110, 'sofa': 120, 'chair': 45, 'Lamp': 70}
filter_products = dict(filter(lambda item: item[1] < 90, products.items()))
print(filter_products)

def filter_product(item):
    return item[1] < 90

filter_lagi = dict(filter(filter_product, products.items()))
print(filter_lagi)

Pembatas.contoh(7)
names = ["John", "Emma", "Jake", "Rachel", "James"]
filtered = list(filter(lambda nama: nama[0] == "J", names))
print(filtered)