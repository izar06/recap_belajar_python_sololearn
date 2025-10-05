print('\nContoh ke-1')
# Daftar lagu yang tersedia
songs = ["Hello", "Yesterday", "Happy", "Hallelujah"]

# Iterasi setiap lagu dalam daftar
for song in songs:
    print("Searching")  # Menunjukkan bahwa program sedang mencari lagu
    if song == "Happy":
        print("Playing " + song)  # Jika lagu adalah "Happy", tampilkan pesan memutar
        break  # Hentikan pencarian setelah lagu ditemukan


print('\nContoh ke-2')
prices = [35, 80, 16, 89, 95, 76]
for price in prices:
  if price > 90:
    break

print('\nContoh ke-3')
prices = [35, 80, 16, 100, 95, 76]

for price in prices:
  if price > 90:
    break
  print(price)
  
print('\nContoh ke-4')
# Daftar harga
prices = [10, 54, 9, 44, 6, 26, 15]

# Inisialisasi total dengan 0
total = 0

# Iterasi setiap harga dalam daftar
for price in prices:
    total += price         # Tambahkan harga ke total
    print(total)           # Cetak total sementara
    if total > 100:        # Jika total melebihi 100
        print("Limit exceeded")  # Cetak peringatan
        break              # Hentikan loop

print('\nContoh ke-5')
# Inisialisasi variabel x dengan nilai 1
x = 1

# Selama x kurang dari 10, lakukan perulangan
while x < 10:
    print(x)           # Cetak nilai x
    if x == 5:         # Jika x sama dengan 5
        print("Stop")  # Cetak "Stop"
        break          # Hentikan perulangan
    x += 1             # Tambahkan 1 ke x


# print('\nContoh ke-6')
# while True:
#   text = input()
#   print(text)
#   if text == 'Stop':
#     break

print('\nContoh ke-7')
# Daftar usia
ages = [13, 19, 22, 8, 75, 34, 26, 41]

# Iterasi setiap usia dalam daftar
for age in ages:
    # Jika usia kurang dari 18, lewati iterasi ini
    if age < 18:
        continue
    # Cetak usia yang 18 atau lebih
    print(age)

print('\nContoh ke-8')
animals = ["cat", "giraffe", "lion", "leopard", "mouse"]
for animal in animals:
  if animal[0] == "l":
    continue
  print(animal)
  
print('\nContoh ke-9')
# Mulai dari hari ke-1
day_number = 1

# Ulangi selama day_number kurang dari atau sama dengan 7
while day_number <= 7:
    # Jika hari ke-4, lewati perintah nyalakan lampu
    if day_number == 5:
        day_number += 1  # Naikkan hari dulu
        continue          # Lompat ke iterasi berikutnya

    # Cetak hari dan perintah nyalakan lampu
    print(day_number, "Turn on the lights!")
    day_number += 1       # Tambah hari

products = ['ball', 'gloves']
colors = ['red', 'blue']
for i in products :
  for j in colors:
    print(j, i)