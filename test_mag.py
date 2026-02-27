from machine import Pin, SoftI2C
import time
import math
from mpu6050 import MPU6050

i2c = SoftI2C(scl=Pin(2), sda=Pin(1))
mpu = None
try:
    mpu = MPU6050(i2c)
    print("MPU6050 Calisiyor. Lutfen saati sallayin...")
except:
    print("MPU6050 Bulunamadi!")
    exit()

threshold = 1.15

while True:
    vals = mpu.get_values()
    # Magnitude hesabı
    raw_sum = vals["AcX"]**2 + vals["AcY"]**2 + vals["AcZ"]**2
    mag = math.sqrt(raw_sum) / 16384
    
    if mag > 1.1: # Sadece hareket olduğunda bas
        print("Raw X: {} Y: {} Z: {} | MAG: {:.2f}".format(vals["AcX"], vals["AcY"], vals["AcZ"], mag))
    
    time.sleep(0.1)
