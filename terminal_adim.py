import serial
import time

def read_steps():
    port = '/dev/cu.usbmodem101'
    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            # Send Ctrl+D to reset and catch the prints
            ser.write(b'\x03')
            time.sleep(0.5)
            ser.write(b'\x04')
            print("ESP32 Resetlendi, veriler bekleniyor...")
            
            start_scan = time.time()
            while time.time() - start_scan < 20: # 20 saniye boyunca izle
                if ser.in_waiting:
                    line = ser.readline().decode('utf-8', 'ignore').strip()
                    if line:
                        print(f"[{time.strftime('%H:%M:%S')}] {line}")
                time.sleep(0.01)
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    read_steps()
