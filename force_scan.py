import serial
import time

def scan_all_pins():
    port = '/dev/cu.usbmodem101'
    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            ser.write(b'\x03') # Interrupt
            time.sleep(0.5)
            ser.write(b'\x03')
            time.sleep(0.5)
            
            # Simple script to scan and print to serial
            script = """
from machine import Pin, SoftI2C
import time
pins = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10]
found = False
for scl in [2, 4, 0, 5, 6, 7]:
    for sda in [3, 1, 0, 5, 6, 7]:
        if scl == sda: continue
        try:
            i2c = SoftI2C(scl=Pin(scl), sda=Pin(sda), freq=100000, timeout=1000)
            devs = i2c.scan()
            if devs:
                print("FOUND: SCL={}, SDA={}, ADDRS={}".format(scl, sda, [hex(d) for d in devs]))
                found = True
        except:
            pass
if not found:
    print("No I2C devices found on any common pins.")
print("DONE_SCAN")
"""
            ser.write(script.encode() + b'\r\n')
            
            start = time.time()
            while time.time() - start < 15:
                if ser.in_waiting:
                    line = ser.readline().decode('utf-8', 'ignore').strip()
                    if "DONE_SCAN" in line:
                        break
                    if line:
                        print(line)
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    scan_all_pins()
