from machine import Pin, SoftI2C
import time

def scan(scl_p, sda_p):
    print(f"Deneme: SCL={scl_p}, SDA={sda_p}...")
    try:
        i2c = SoftI2C(scl=Pin(scl_p), sda=Pin(sda_p), freq=100000)
        d = i2c.scan()
        if d: print(f"  -> BULDUM: {[hex(x) for x in d]}")
        else: print("  -> Yok.")
    except Exception as e:
        print(f"  -> Hata: {e}")

scan(4, 1)
scan(2, 3)
scan(0, 1)
scan(10, 8)
