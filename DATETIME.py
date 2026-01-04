# PYTHON DATETIME
import datetime

now = datetime.datetime.now()
print(now)   # tanggal & waktu sekarang
print(now.date())  # tanggal saja
print(now.year)   # tahun
print(now.strftime("%A"))  # nama hari  #

# Bikin tanggal manual
date = datetime.datetime(2020, 5, 17)
print(date)   # 2020-05-17 00:00:00

# Format tanggal
print(now.strftime("%Y-%m-%d %H:%M:%S"))  # ISO 8601


# 📌 strftime = kontrol tampilan tanggal