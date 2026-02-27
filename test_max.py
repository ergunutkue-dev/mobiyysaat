from machine import Pin, SoftI2C
import time

print("MAX30100 (Pin 4, 1) Kontrolü...")

try:
    i2c = SoftI2C(scl=Pin(4), sda=Pin(1), freq=100000) # Dusuk frekansla dene
    devices = i2c.scan()
    print("Bulunan adresler:", [hex(d) for d in devices])
    if 0x57 in devices:
        print(">> BASARILI: Nabiz sensoru (0x57) bulundu! <<")
    else:
        print("Sensor bu pinlerde bulunamadi.")
except Exception as e:
    print(f"Hata olustu: {e}")
