# Define the number of iterations
for i in range(3):
    # Statement that gets repeated
    print("Hello")


for i in range(1,10):
    print(i)

for box in range(50):
  print("Package A")
  print("Task complete")

# for something in range(3):
#     print(something)

for i in range(3):
  print(i < 1)
    
for i in range(3):
  print("First")
  print("Second")
  
  
print('\nWhile Loops')

# seats = 500
# while seats > 0:
#     print('sell tickets')
#     seats -= 1

counter = 0
while counter <= 4:
  print(counter)
  counter = counter + 1
  
'''
Secara umum, gunakan perulangan for ketika Anda sudah mengetahui jumlah iterasinya, 
dan gunakan perulangan while ketika ada kondisi yang perlu dipenuhi.
'''

print('\nOperasi Pembanding operation')
print(5 == 5)  # is 5 equal to 5?
print(5 == 7)  # is 5 equal to 7?
print(5 != 7)  # is 5 different from 7?
print(5 != 5)  # is 5 different from 5?
print(5 <= 5)  # is 5 less than or equal to 5?
print(5 >= 5)  # is 5 greater than or equal to 5?

password = "SecretWord"
guess = "1234"
print(guess != password)

# password = "SecretWord"
# guess = input()
# while guess != password:  
#   guess = input() 
# print("Access Granted")

print('\nPerulangan di materi List')
print('\nContoh ke-1')
for i in range(3):
  print("Alarm")
  
print('\nContoh ke-2')
products = ['milk', 'eggs', 'apples']

print('bananas' in products)
print('milk' in products)

print('\nContoh ke-3')
products = ['milk', 'eggs', 'apples']

for i in products:
    print(i)

print('\nContoh ke-4')
new_users = ['Tom', 'Mery', 'Anna']

for i in new_users:
    print("Welcome, " + i)
