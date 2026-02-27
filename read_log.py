import serial
import time

s = serial.Serial('/dev/cu.usbmodem101', 115200, timeout=1)
s.write(b'\x03')
time.sleep(0.5)
s.write(b'\x04')
time.sleep(3)
data = s.read(s.in_waiting)
print(data.decode('utf-8', 'ignore'))
s.close()
