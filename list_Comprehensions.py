from pembatas import Pembatas

Pembatas.contoh(1)

nums = []
for i in range(1,51):
    nums.append(i)

print(nums)

Pembatas.contoh(2)
nums = [x for x in range(1,51)]
print(nums)

'''
<variabel> = [<ekspresi> for <item> in <iterable>]
Penjelasan:

<variabel>: variabel yang akan menyimpan list yang baru dibuat.

<ekspresi>: operasi yang dilakukan pada setiap item. Jika tidak ada aksi khusus, maka item itu sendiri akan digunakan.

<item>: item saat ini yang sedang diproses.

<iterable>: objek yang dapat diiterasi, seperti range, list, string, tuple, dan set.
'''

Pembatas.contoh(3)
nums = [x*2 for x in range(1,10)]
print(nums)

Pembatas.contoh(4)
nums = [x+2 for x in range(10)]
print(nums)

Pembatas.contoh(5)

tags = ["travel", "vacation", "journey"]
hastag = ["#" + " " + x for x in tags]
print(hastag)

Pembatas.contoh(6)
users = ["Brandon", "Emma", "Brian",
         "Sophia", "Bella", "Ethan",
         "Ava", "Benjamin", "Mia", "Chloe"]

group = [x for x in users if x[0] == "B"]

print(group)


Pembatas.contoh(7)
sports = ["Football", "Basketball", "Tennis", "Golf", "Volleyball"]
group = [x for x in sports if "ball" in x]
print(group)