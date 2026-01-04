# PYTHON MODULES

# Module = file .py berisi fungsi / data

mymodule.py
def greeting(name):
    print("Hello", name)  # Fungsi greeting

person = {
    "name": "John",
    "age": 36
}

# Pakai module
import mymodule

mymodule.greeting("Riq")
print(mymodule.person["age"])  # 36

# Alias
import mymodule as mm
mm.greeting("Gap")

# Import sebagian
from mymodule import person
print(person["name"]) # John