# PYTHON RANGE
# range() = generator angka immutable (ga bisa diubah)

# range(stop) -> mulai dari 0 sampai stop-1
r1 = range(5)
print(list(r1))  # [0, 1, 2, 3, 4]

# range(start, stop)
r2 = range(3, 8)
print(list(r2))  # [3, 4, 5, 6, 7]

# range(start, stop, step)
r3 = range(2, 10, 2)
print(list(r3))  # [2, 4, 6, 8]

# Dipakai di loop
for i in range(5):
    print(i)  # looping 0 - 4

# Slicing & cek isi
r = range(10)

print(r[2])     # ambil index ke-2
print(list(r[:4]))  # slicing range

print(6 in r)   # True
print(11 in r)  # False

print(len(r))   # panjang range
