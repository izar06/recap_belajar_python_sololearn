from pembatas import Pembatas
Pembatas.contoh(1)
my_menu = ["Pizza", "Burger", "Salad"]

def show_menu(menu):
    print(menu)

show_menu(my_menu)

Pembatas.contoh(2)
# empty list
new_menu = []

# dishes for the new menu
dish1 = "Pasta"
dish2 = "Pizza"
dish3 = "Salad"

# function definition
def add_to_menu(menu, dish):
    menu.append(dish)

# adding dish 1
add_to_menu(new_menu, dish1)
print(new_menu)

# adding dish 2
add_to_menu(new_menu, dish2)
print(new_menu)

# adding dish 3
add_to_menu(new_menu, dish3)
print(new_menu)

Pembatas.contoh(3)
cart = []

def add_to_cart(cart):
    # taking user input
    product = input()
    cart.append(product)
    print(cart)

add_to_cart(cart)

Pembatas.contoh(4)
delivery = True

def to_deliver(delivery):
    if delivery == True:
        print("Enter your address")

to_deliver(delivery)

Pembatas.contoh(5)
def my_function(score):
  if score >= 70:
    return True

print(my_function(50))

Pembatas.contoh(6)
books = ['1984', 'War and Peace', 'The Great Gatsby']
book = 'Animal Farm'

def book_in_library(books, book):
    return book in books

print(book_in_library(books, book))

Pembatas.contoh(7)
prices = [33, 49, 55, 14]

# total price
total = sum(prices)
print("Total Price:", total)

# number of products
number_of_products = len(prices)
print("Count:", number_of_products)

# calculating the average
avg_price = total / number_of_products
print("Average Price:", avg_price)

Pembatas.contoh(8)
ages = [25, 36, 33, 19, 56]

sorted_ages = sorted(ages)
print(sorted_ages)


Pembatas.contoh(9)
prices = [503.9, 199.9, 254.5, 39.9]
srt_prices = sorted(prices)
print(srt_prices[1])

Pembatas.contoh(10)
players = ["Zoe", "Liam", "Emma", "Noah", "Olivia"]

# sorting names
srt_players = sorted(players)

print(srt_players)


ages = [25, 36, 33, 19, 56]
s_ages = sorted(ages, reverse=True)
print(s_ages[0:3])