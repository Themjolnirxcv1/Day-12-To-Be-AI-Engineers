# PYTHON JSON
# JSON = format data buat API, config, dll

# JSON → Python
import json

data = '{ "name":"John", "age":30 }'
result = json.loads(data)           # jadi dict

print(result["age"])    # 30

# Python → JSON
person = {
    "name": "Riq",
    "age": 18,
    "active": True
}

json_data = json.dumps(person, indent=4)
print(json_data)    # JSON string rapi


# 📌 Mapping penting:
    # dict → object
    # list → array
    # True → true
    # None → null