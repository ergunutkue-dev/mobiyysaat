from machine import Pin, SoftI2C
import time

print("DERIN I2C TARAMASI...")
pins = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for sda in pins:
    for scl in pins:
        if sda == scl: continue
        try:
            i2c = SoftI2C(sda=Pin(sda), scl=Pin(scl), timeout=50000)
            d = i2c.scan()
            if d:
                print(f"SDA:{sda}, SCL:{scl} -> {d}")
        except:
            pass
print("Bitti.")
