from machine import Pin, SoftI2C
import time

available_pins = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Kapsamli I2C Pin Taramasi Baslatiliyor...")

for scl_p in [2, 4, 0, 5]: # Oncelikli SCL pinleri
    for sda_p in [3, 1, 0, 5]: # Oncelikli SDA pinleri
        if scl_p == sda_p: continue
        try:
            i2c = SoftI2C(scl=Pin(scl_p), sda=Pin(sda_p), timeout=10000)
            devices = i2c.scan()
            if devices:
                print(f"SCL:{scl_p}, SDA:{sda_p} -> Cihazlar: {[hex(d) for d in devices]}")
        except:
            pass

print("Tarama bitti.")
