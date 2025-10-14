from pembatas import Pembatas
Pembatas.contoh(1)
def total(price, count):
  return price * count

print(total(2,3))

Pembatas.contoh(2)
greet = lambda name: "Welcome " + name
print(greet("izar"))

Pembatas.contoh(3)
discount = lambda price: price * 0.9
print(discount(100))

Pembatas.contoh(4)
res = (lambda x, y: x + y) (2,3)
print(res)

Pembatas.contoh(5)
def mult(n):
    return lambda a : a * n

doubler = mult(2)
tripler = mult(3)

print(doubler(5))
print(tripler(5))

