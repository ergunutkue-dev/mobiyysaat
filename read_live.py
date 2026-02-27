import serial
import time

s = serial.Serial('/dev/cu.usbmodem101', 115200, timeout=1)
# Sadece dinle, main.py zaten print yapıyor olmalı
print("ESP32 Dinleniyor... (15 saniye)")
start = time.time()
while time.time() - start < 15:
    if s.in_waiting:
        print(s.read(s.in_waiting).decode('utf-8', 'ignore'), end='')
    time.sleep(0.01)
s.close()
