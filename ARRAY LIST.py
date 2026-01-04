# PYTHON ARRAYS (LIST)
# Python ga punya array native → list = array versi Python

cars = ["Ford", "Volvo", "BMW"]

# akses item
print(cars[0])

# ubah item
cars[0] = "Toyota"

# panjang list
print(len(cars))

# Loop list
for car in cars:
    print(car)

# Add & remove
cars.append("Honda")  # tambah di akhir
cars.pop(1)           # hapus index tertentu
cars.remove("BMW")    # hapus berdasarkan value
#
# Copy list
new_cars = cars.copy()  # shallow copy


# 📌 List = mutable, fleksibel, sering dipakai