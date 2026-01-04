# PYTHON ITERATORS
    # Iterable = bisa diloop
    # Iterator = alat buat ngambil satu per satu

mytuple = ("apple", "banana", "cherry")
it = iter(mytuple)

print(next(it))       # apple
print(next(it))      # banana
print(next(it))      # cherry

# String juga iterable
text = "banana"
it = iter(text)

for char in it:
    print(char)        # b a n a n a

# Custom Iterator (kelas sendiri)
class Counter:
    def __iter__(self):
        self.num = 1
        return self

    def __next__(self):
        if self.num <= 5:
            x = self.num
            self.num += 1
            return x
        else:
            raise StopIteration  # wajib biar berhenti

for n in Counter():
    print(n)              # 1 2 3 4 5


# 📌 Kalau ga ada StopIteration → infinite loop (selamat, CPU lu panas)