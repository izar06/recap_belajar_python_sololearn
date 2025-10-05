print('\nContoh ke-1')
# Daftar nilai yang akan diperiksa
scores = [45, 67, 89, 34, 56, 77, 49, 91, 52]

# Melakukan iterasi pada setiap nilai dalam list scores
for score in scores:
    # Mengecek apakah nilai lebih besar atau sama dengan 70
    if score >= 70:
        # Jika iya, cetak nilai tersebut
        print(score)


print('\nContoh ke-2')
# Inisialisasi penghitung jumlah TV dengan nilai awal 0
counter = 0

# Daftar perangkat yang akan diperiksa
devices = ['PC', 'TV', 'PS', 'TV', 'PS', 'Xbox', 'TV']

# Iterasi setiap perangkat dalam daftar
for device in devices:
    # Jika perangkat adalah 'TV'
    if device == 'TV':
        # Tambahkan 1 ke penghitung
        counter = counter + 1

# Cetak jumlah TV yang ditemukan
print("Number of TVs:", counter)

print('\nContoh ke-3')
# Kalimat yang akan diperiksa
message = "You have a new message"

# Inisialisasi penghitung huruf 'a'
count = 0

# Iterasi setiap karakter dalam string message
for i in message:
    # Jika karakter adalah 'a'
    if i == 'a':
        # Tambahkan 1 ke penghitung
        count += 1

# Cetak jumlah huruf 'a' yang ditemukan
print(count)

print('\nContoh ke-4')
# Daftar nilai yang akan dijumlahkan
scores = [7, 5, 8, 10, 8]

# Inisialisasi total dengan 0
total = 0

# Iterasi setiap nilai dalam list scores
for i in scores:
    # Tambahkan nilai i ke total
    total += i

# Cetak hasil total dari semua nilai
print("Total:", total)


print('\nContoh ke-5')
animals = ['cat', 'turtle', 'tiger', 'dog', 'lion']
for i in animals:
  if 'r' in i:
    print(i)
