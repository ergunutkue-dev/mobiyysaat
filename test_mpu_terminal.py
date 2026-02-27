from machine import Pin, SoftI2C
import time
import math

class MPU:
    def __init__(self, i2c):
        self.i2c = i2c
        self.i2c.writeto_mem(0x68, 0x6B, b'\x00')
    def get_mag(self):
        d = self.i2c.readfrom_mem(0x68, 0x3B, 6)
        x = (d[0]<<8|d[1]); x = x if x<32768 else x-65536
        y = (d[2]<<8|d[3]); y = y if y<32768 else y-65536
        z = (d[4]<<8|d[5]); z = z if z<32768 else z-65536
        return math.sqrt(x*x+y*y+z*z)/16384

try:
    i2c = SoftI2C(scl=Pin(2), sda=Pin(3))
    m = MPU(i2c)
    print("BASLADI")
    for _ in range(100):
        print("MAG:{:.2f}".format(m.get_mag()))
        time.sleep(0.1)
except Exception as e:
    print("HATA:", e)
