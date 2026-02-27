import socket
import network
import time

def test_dns(host):
    print(f"DNS testi yapiliyor: {host}")
    try:
        addr = socket.getaddrinfo(host, 1883)[0][-1]
        print(f"Basarili! {host} -> {addr}")
        return True
    except Exception as e:
        print(f"HATA: {host} çözülemedi! {e}")
        return False

def test_conn(host, port=1883):
    print(f"Baglanti testi yapiliyor: {host}:{port}")
    try:
        s = socket.socket()
        s.settimeout(5)
        addr = socket.getaddrinfo(host, port)[0][-1]
        s.connect(addr)
        print("Baglanti KURULDU!")
        s.close()
        return True
    except Exception as e:
        print(f"Baglanti HATASI: {e}")
        return False

# WiFi zaten baglidir ama garantiye alalim
sta_if = network.WLAN(network.STA_IF)
if sta_if.isconnected():
    print("WiFi Hazir:", sta_if.ifconfig()[0])
    test_dns("broker.emqx.io")
    test_conn("broker.emqx.io")
    print("---")
    test_dns("mqtt.eclipseprojects.io")
    test_conn("mqtt.eclipseprojects.io")
    print("---")
    test_dns("broker.hivemq.com")
    test_conn("broker.hivemq.com")
else:
    print("WiFi Bagli Degil!")
