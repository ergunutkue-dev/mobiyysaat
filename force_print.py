import serial
import time

port = '/dev/cu.usbmodem101'
try:
    with serial.Serial(port, 115200, timeout=1) as ser:
        ser.write(b'\x03') # Stop main.py
        time.sleep(1)
        # Force print loop - Raw REPL mode
        ser.write(b'\x01') 
        time.sleep(0.5)
        
        script = """
import time
from machine import Pin, SoftI2C
from mpu6050 import MPU6050
import math
i2c = SoftI2C(scl=Pin(2), sda=Pin(3))
mpu = MPU6050(i2c)
for i in range(20):
    vals = mpu.get_values()
    mag = math.sqrt(vals['AcX']**2 + vals['AcY']**2 + vals['AcZ']**2) / 16384
    print("M:{:.2f}".format(mag))
    time.sleep(0.1)
"""
        ser.write(script.encode() + b'\x04')
        
        start = time.time()
        while time.time() - start < 5:
            if ser.in_waiting:
                print(ser.read(ser.in_waiting).decode('utf-8', 'ignore'), end='')
            time.sleep(0.1)
        
        ser.write(b'\x02') # Back to normal REPL
        ser.write(b'\x04') # Soft reset back to main.py
except Exception as e:
    print(e)
