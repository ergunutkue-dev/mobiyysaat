from machine import Pin, SoftI2C
import time

print("--- MAX30100 HIZLI TEST ---")
# Oncelikle Sizin taktığınız pinleri (4 ve 1) temiz bir sekilde deneyelim
try:
    # Pinleri bastan tanimla
    scl_pin = Pin(4, Pin.IN, Pin.PULL_UP)
    sda_pin = Pin(1, Pin.IN, Pin.PULL_UP)
    i2c = SoftI2C(scl=scl_pin, sda=sda_pin, freq=100000)
    
    print("Tarama yapiliyor (Pin 4, 1)...")
    devices = i2c.scan()
    if devices:
        print("Bulunan cihazlar:", [hex(d) for d in devices])
        if 0x57 in devices:
            print("!!! NABIZ SENSORU BULUNDU (0x57) !!!")
    else:
        print("Maalesef bu pinlerde cihaz yok.")
except Exception as e:
    print("Hata:", e)

# Alternatif: Pin 2 ve 3 (Ekranin pinleri)
try:
    print("\nEkran pinleri deneniyor (Pin 2, 3)...")
    i2c_alt = SoftI2C(scl=Pin(2), sda=Pin(3), freq=100000)
    devices_alt = i2c_alt.scan()
    print("Bulunan cihazlar:", [hex(d) for d in devices_alt])
except:
    pass
