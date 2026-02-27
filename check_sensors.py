from machine import Pin, SoftI2C
import time

print("--- I2C Tarama Baslatiliyor ---")

# Bus 1: OLED ve MPU6050 (Geleneksel olarak Pin 2, 3)
print("Bus 1 (Pin 2-SCL, 3-SDA) taraniyor...")
i2c1 = SoftI2C(scl=Pin(2), sda=Pin(3))
devices1 = i2c1.scan()
if devices1:
    for d in devices1:
        print(f"Cihaz bulundu: {hex(d)}")
else:
    print("Bus 1'de cihaz bulunamadi.")

print("\nBus 2 (Pin 4-SCL, 1-SDA) taraniyor...")
# Bus 2: MAX30100 (Pin 4, 1)
try:
    i2c2 = SoftI2C(scl=Pin(4), sda=Pin(1))
    devices2 = i2c2.scan()
    if devices2:
        for d in devices2:
            print(f"Cihaz bulundu: {hex(d)}")
            if d == 0x57:
                print(">> MAX30100 (Nabiz) TESPIT EDILDI! <<")
    else:
        print("Bus 2'de cihaz bulunamadi.")
except Exception as e:
    print(f"Bus 2 hatasi: {e}")

print("--- Tarama Tamamlandi ---")
