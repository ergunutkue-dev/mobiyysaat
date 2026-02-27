import paho.mqtt.client as mqtt
import time
import random

def on_message(client, userdata, msg):
    print(f">>> GELEN VERI: {msg.payload.decode()}")

cid = "mobiyy_pc_" + str(random.randint(10000, 99999))
print(f"PC Subscriber baslatiliyor (ID: {cid})...")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect("broker.hivemq.com", 1883, 60)
client.subscribe("mobiyy/ensar/veri")
client.loop_start()
print("Dinleniyor: mobiyy/ensar/veri (60 saniye)...")

time.sleep(60)
client.loop_stop()
print("Bitti.")
