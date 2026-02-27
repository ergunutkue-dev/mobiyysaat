import serial
import time

def monitor_steps():
    port = '/dev/cu.usbmodem101'
    try:
        with serial.Serial(port, 115200, timeout=1) as ser:
            print("-----------------------------------------")
            print(f"CANLI ADIM TAKIBI BASLADI ({port})")
            print("ESP32'yi hareket ettirdikçe adımları burada göreceksiniz.")
            print("Durdurmak için Ctrl+C tuşlarına basın.")
            print("-----------------------------------------")
            
            # ESP32'ye bir enter gönderip bağlantıyı canlandıralım
            ser.write(b'\r\n')
            
            while True:
                if ser.in_waiting:
                    line = ser.readline().decode('utf-8', 'ignore').strip()
                    # Sadece adım bilgisini içeren satırları veya MQTT mesajlarını süzüp gösterelim
                    if "Adim:" in line:
                         print(f"👉 {line}")
                    elif "MPU6050" in line:
                         print(f"ℹ️ {line}")
                    elif "Sistem Hatasi" in line:
                         print(f"❌ {line}")
                time.sleep(0.01)
    except KeyboardInterrupt:
        print("\nTakip durduruldu.")
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    monitor_steps()
