import serial
import time

port = "/dev/cu.usbmodem101"
ser = serial.Serial(port, 115200, timeout=2)
time.sleep(0.5)

# Hard reset via DTR toggle
ser.dtr = False
time.sleep(0.1)
ser.dtr = True
time.sleep(2)

# Read boot output
start = time.time()
while time.time() - start < 30:
    if ser.in_waiting:
        line = ser.readline().decode(errors='ignore').strip()
        if line:
            print(line)
    else:
        time.sleep(0.1)

ser.close()
