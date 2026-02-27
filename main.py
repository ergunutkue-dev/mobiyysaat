from machine import Pin, SoftI2C, RTC
import time
import json
from mpu6050 import MPU6050
from ssd1306 import SSD1306_I2C
import math
import bluetooth
import struct

# --- AYARLAR ---
# WiFi tamamen kaldirildi. Sadece BLE aktif.

# --- DEGISKENLER ---
adim = 0
yanan = 0.0
weight = 87.0
threshold = 2.6
UTC_OFFSET = 3 * 3600
last_adim_time = 0
is_stepping = False
nabiz = 0
rtc = RTC()
baglanti_modu = "BLE"

# --- DONANIM KURULUMU ---
mpu = None
display = None

try:
    i2c_genel = SoftI2C(scl=Pin(2), sda=Pin(3), freq=400000)
    try:
        display = SSD1306_I2C(128, 64, i2c_genel, addr=0x3C) # Standart adres 0x3C
        display.fill(0)
        display.text("Mobiyy Saat", 25, 20)
        display.text("BLE Modu", 35, 40)
        display.show()
        print("OLED Baslatildi")
    except Exception as e:
        # Alternatif adres dene
        try:
            display = SSD1306_I2C(128, 64, i2c_genel, addr=0x27)
            print("OLED 0x27 adresinde bulundu")
        except:
            print("OLED bulunamadi:", e)

    try:
        mpu = MPU6050(i2c_genel)
        print("MPU6050 Baslatildi!")
    except:
        print("MPU6050 bulunamadi.")

except Exception as e:
    print("I2C Kurulum Hatasi:", e)

# ==========================================
#  BLE (Bluetooth Low Energy) MODULU
# ==========================================
_IRQ_CENTRAL_CONNECT = 1
_IRQ_CENTRAL_DISCONNECT = 2
_IRQ_GATTS_WRITE = 3

# Nordic UART Service (NUS) UUID'leri
_NUS_UUID = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
_NUS_TX = (bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"), bluetooth.FLAG_NOTIFY,)
_NUS_RX = (bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"), bluetooth.FLAG_WRITE,)
_NUS_SERVICE = (_NUS_UUID, (_NUS_TX, _NUS_RX,),)

ble = None
ble_conn_handle = None
ble_tx_handle = None
ble_connected = False

def ble_irq(event, data):
    global ble_conn_handle, ble_connected, threshold
    if event == _IRQ_CENTRAL_CONNECT:
        ble_conn_handle = data[0]
        ble_connected = True
        print("BLE: Telefon BAGLANDI!")
    elif event == _IRQ_CENTRAL_DISCONNECT:
        ble_conn_handle = None
        ble_connected = False
        print("BLE: Telefon AYRILDI")
        ble_reklam_baslat()
    elif event == _IRQ_GATTS_WRITE:
        buffer = ble.gatts_read(data[1])
        cmd = buffer.decode().strip()
        print("BLE Komut:", cmd)
        if cmd.startswith("THRESHOLD:"):
            threshold = float(cmd.split(":")[1])
            print("BLE Yeni Esik:", threshold)

def ble_baslat():
    global ble, ble_tx_handle
    try:
        ble = bluetooth.BLE()
        ble.active(True)
        ble.irq(ble_irq)
        ((ble_tx_handle, _),) = ble.gatts_register_services((_NUS_SERVICE,))
        ble_reklam_baslat()
        return True
    except Exception as e:
        print("BLE Hatasi:", e)
        return False

def ble_reklam_baslat():
    if not ble: return
    isim = b"Mobiyy Saat"
    payload = bytes([0x02, 0x01, 0x06])
    payload += bytes([len(isim) + 1, 0x09]) + isim
    ble.gap_advertise(100_000, adv_data=payload)
    print("BLE reklam basladi: 'Mobiyy Saat'")

def ble_veri_gonder(veri_str):
    global ble_tx_handle, ble_conn_handle
    if not ble_connected or ble_conn_handle is None: return
    try:
        data = veri_str.encode()
        for i in range(0, len(data), 20):
            ble.gatts_notify(ble_conn_handle, ble_tx_handle, data[i:i+20])
            time.sleep_ms(10)
    except Exception as e:
        print("BLE Gonderim Hatasi:", e)

# ==========================================
#  BAŞLATMA
# ==========================================
print("\n=== BLE MODU AKTIF EDILIYOR ===")
if ble_baslat():
    print("Durum: Bluetooth LE Yayinda")
else:
    print("HATA: Bluetooth baslatilamadi!")

# ==========================================
#  EKRAN GUNCELLEME
# ==========================================
def ekrani_guncelle():
    if not display: return
    try:
        display.fill(0)
        display.text("Mobiyy Saat", 20, 0)
        display.text("-" * 20, 0, 10)
        display.text("ADIM : {}".format(adim), 0, 25)
        display.text("KALORI: {:.2f}".format(yanan), 0, 40)
        ble_dur = "BLE: " + ("BAGLI" if ble_connected else "BEKLIYOR")
        display.text(ble_dur, 0, 55)
        display.show()
    except:
        pass

# ==========================================
#  VERI GONDERME
# ==========================================
def veri_gonder():
    global yanan
    yanan = adim * (weight * 0.0005)
    payload = json.dumps({
        "adim": adim,
        "kalori": round(yanan, 2),
        "nabiz": nabiz,
        "threshold": threshold,
        "mod": "BLE"
    })
    
    if ble_connected:
        ble_veri_gonder(payload)
        print(">>> BLE:", payload)

# ==========================================
#  ANA DONGU
# ==========================================
print("\n=== ANA DONGU BASLIYOR (SADECE BLE) ===")

last_msg_time = 0
last_display_time = 0

while True:
    try:
        # --- ADIM SAYAR ---
        if mpu:
            try:
                vals = mpu.get_values()
                accel_mag = math.sqrt(vals["AcX"]**2 + vals["AcY"]**2 + vals["AcZ"]**2) / 16384
                now_ms = time.ticks_ms()
                if accel_mag > threshold and not is_stepping:
                    if time.ticks_diff(now_ms, last_adim_time) > 600:
                        adim += 1
                        is_stepping = True
                        last_adim_time = now_ms
                        print(">> ADIM! ({:.2f})".format(accel_mag))
                elif accel_mag < (threshold - 0.1) and is_stepping:
                    if accel_mag < 1.1:
                        is_stepping = False
            except:
                pass

        # --- EKRAN & VERI (Her saniye) ---
        now = time.ticks_ms()
        if time.ticks_diff(now, last_msg_time) > 1000:
            ekrani_guncelle()
            veri_gonder()
            last_msg_time = now

        time.sleep(0.01)

    except Exception as e:
        print("Sistem Hatasi:", e)
        time.sleep(1)
