from pembatas import Pembatas
'''
🎓 Poin Penting dari Pelajaran (Lesson Takeaways)

Kerja bagus! Kamu telah menyelesaikan pelajaran.
Berikut adalah tabel untuk membantumu meringkas tipe-tipe koleksi di Python:

Tipe Koleksi	Dapat Diubah (Mutable)	Terurut (Ordered)	Bisa Diindeks (Indexing)	Duplikat Diizinkan (Duplicates)
Lists	✅ Ya	✅ Ya	✅ Ya	✅ Ya
Tuples	❌ Tidak	✅ Ya	✅ Ya	✅ Ya
Sets	✅ Ya	❌ Tidak	❌ Tidak	❌ Tidak
'''

Pembatas.contoh(1)
colors = ["Yellow", "Red", "Blue"]
print("Original list:")
print(colors)

# making changes
colors[1] = "Orange"
colors.append("Black")
print("Changed list:")
print(colors)

'''
tupple tidak bisa diubah/immutable
list bisa di ubah/mutable
'''
Pembatas.contoh(2)
ids = (1906, 9371, 8237, 3901)    # -> Ini Tuple
users = ["Mery", "Anna", "Bob"]   # -> Ini List
message = "Registered"     # -> Ini String

Pembatas.contoh(3)
scores = (7, 9, 9, 8, 9)

print("# of 7:", scores.count(7))
print("# of 9:", scores.count(9))
print("# of 2:", scores.count(2))


Pembatas.contoh(4)
points = (12, 14, 9, 10, 9)

for point in points:
    if point > 10:
        print(point, ": passed")

Pembatas.contoh(5)
birthday_date = (12, "August", 1993)
day, month, year = birthday_date

print(day, month, year)
print(day)
print(month)
print(year)


Pembatas.contoh(6)
scores = (98, 96, 91, 88, 64)
winner, *rest = scores

print(winner)
print(rest)

Pembatas.contoh(7)
dishes = ["Salad", "BBQ", "Spaghetti"]
guests = {"Mery", "Anna", "Jonathan"}
print(dishes[0])
# print(guests[0])

Pembatas.contoh(8)
# Ini contoh sets
teman = {'Febri', 'Feb', 'syah', 'Febri'}
print(teman)

Pembatas.contoh(9)
students = {'Amanda', 'Robert', 'Alice', 'John', 'Robert'}
print(students[0])

Pembatas.contoh(10)
car_stats = {"Audi", "Q5", 2008, 3.0}
print(car_stats)

Pembatas.contoh(11)
guests = {'Anna', 'Mery', 'Jonathan'}

# adding 'Robert'
guests.add('Robert')

# removing 'Mery'
guests.remove('Mery')

print(guests)


Pembatas.contoh(12)
students = {'Amanda', 'Robert', 'Alice'}
students.clear()
students.add('John')
print(students)

Pembatas.contoh(13)
set1 = {'apple', 'banana'}
set2 = {'banana', 'cherry'}

combined_set = set1.union(set2)
print(combined_set)


Pembatas.contoh(14)
set1 = {'apple', 'banana', 'cherry'}
set2 = {'banana', 'orange'}

unique = set1.difference(set2)
print(unique)


