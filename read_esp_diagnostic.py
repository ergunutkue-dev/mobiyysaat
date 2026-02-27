import serial
import time
import sys

def check_esp_output():
    port = '/dev/cu.usbmodem101'
    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            print(f"Port {port} acildi. Reset gonderiliyor...")
            # Interrupt current running script
            ser.write(b'\x03')
            time.sleep(0.5)
            ser.write(b'\x03')
            time.sleep(0.5)
            
            # Send test code directly
            test_code = """
from machine import Pin, SoftI2C
i2c1 = SoftI2C(scl=Pin(2), sda=Pin(3))
print("I2C_1:", i2c1.scan())
i2c2 = SoftI2C(scl=Pin(4), sda=Pin(1))
print("I2C_2:", i2c2.scan())
"""
            ser.write(b'\x01') # Raw repl mode
            time.sleep(0.1)
            ser.write(test_code.encode() + b'\x04') # End of data
            
            start_time = time.time()
            while time.time() - start_time < 3:
                if ser.in_waiting:
                    line = ser.read(ser.in_waiting).decode('utf-8', 'ignore')
                    print(line, end='')
                time.sleep(0.1)
            
            ser.write(b'\x02') # Normal repl mode
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    check_esp_output()
