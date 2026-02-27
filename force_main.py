import serial
import time

def force_main():
    port = '/dev/cu.usbmodem101'
    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            # Safely exit any REPL mode
            ser.write(b'\x02') # Ctrl+B - Exit raw REPL
            time.sleep(0.2)
            ser.write(b'\x03') # Ctrl+C - Stop current script
            time.sleep(0.2)
            ser.write(b'\x04') # Ctrl+D - Soft reset (runs main.py)
            
            print("ESP32 Normal moda donduruldu. Adımlar bekleniyor...")
            
            # Watch for 30 seconds
            end = time.time() + 30
            while time.time() < end:
                if ser.in_waiting:
                    line = ser.readline().decode('utf-8', 'ignore').strip()
                    if line:
                        print(line)
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    force_main()
