import serial
import time

port = '/dev/cu.usbmodem101'
print(f"--- {port} üzerinden Adım Verisi İzleniyor ---")
print("Cihazı hareket ettirdikçe Adim: değerini görmelisiniz.")
print("Durdurmak için Ctrl+C...")

try:
    with serial.Serial(port, 115200, timeout=1) as ser:
        # Kodun çalıştığından emin olmak için bir reset atalım
        ser.write(b'\x03')
        time.sleep(0.5)
        ser.write(b'\x04')
        
        while True:
            if ser.in_waiting:
                line = ser.readline().decode('utf-8', 'ignore').strip()
                if "Adim:" in line:
                    print(line)
            time.sleep(0.01)
except KeyboardInterrupt:
    print("\nİzleme durduruldu.")
except Exception as e:
    print(f"Hata: {e}")
