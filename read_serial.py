import serial
import time

try:
    s = serial.Serial('/dev/cu.usbmodem101', 115200, timeout=1)
    s.write(b'\x03') # Ctrl+C
    time.sleep(0.1)
    s.write(b'\x04') # Ctrl+D (Soft Reset)
    print("Reset gonderildi, loglar bekleniyor...")
    start = time.time()
    while time.time() - start < 5:
        line = s.readline()
        if line:
            print(line.decode('utf-8', 'ignore').strip())
    s.close()
except Exception as e:
    print(f"Hata: {e}")
