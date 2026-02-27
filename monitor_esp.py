import serial
import time

def monitor():
    port = '/dev/cu.usbmodem101'
    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            print(f"{port} izleniyor... ESP32'yi resetleyin veya bekleyin.")
            # Send Ctrl+D to trigger soft reset and see init logs
            ser.write(b'\x03') # Interrupt
            time.sleep(0.2)
            ser.write(b'\x04') # Soft reset
            
            end_time = time.time() + 10
            while time.time() < end_time:
                if ser.in_waiting:
                    line = ser.readline().decode('utf-8', 'ignore').strip()
                    if line:
                        print(f"ESP32: {line}")
                time.sleep(0.01)
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    monitor()
