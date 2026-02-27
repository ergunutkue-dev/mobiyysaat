from machine import Pin, SoftI2C
import time

print("Ekran Kontrolü (Pin 2, 3)...")

try:
    i2c = SoftI2C(scl=Pin(2), sda=Pin(3))
    devices = i2c.scan()
    print("Bulunan adresler:", [hex(d) for d in devices])
    if 0x27 in devices:
        print(">> OLED (0x27) hala burada! <<")
    if 0x57 in devices:
        print(">> MAX30100 (0x57) de bu hatta bulundu! <<")
except Exception as e:
    print(f"Hata: {e}")
