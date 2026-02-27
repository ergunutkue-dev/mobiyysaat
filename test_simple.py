from machine import Pin, SoftI2C
import time

i2c = SoftI2C(scl=Pin(2), sda=Pin(3))
print("Tarama(2,3):", i2c.scan())

i2c2 = SoftI2C(scl=Pin(4), sda=Pin(1))
print("Tarama(4,1):", i2c2.scan())
