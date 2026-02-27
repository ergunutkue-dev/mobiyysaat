from machine import Pin, SoftI2C
import time
import math

i2c = SoftI2C(scl=Pin(2), sda=Pin(3))
from mpu6050 import MPU6050
mpu = MPU6050(i2c)

print("CANLI VERI BASLIYOR (10 saniye)...")
for i in range(100):
    vals = mpu.get_values()
    mag = math.sqrt(vals['AcX']**2 + vals['AcY']**2 + vals['AcZ']**2) / 16384
    print("Magnitude: {:.2f}".format(mag))
    time.sleep(0.1)
