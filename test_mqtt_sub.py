import paho.mqtt.client as mqtt
import time

def on_message(client, userdata, msg):
    print(f"[{time.strftime('%H:%M:%S')}] TOPIC: {msg.topic}, PAYLOAD: {msg.payload.decode()}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
print("Eclipse Broker'a bağlanılıyor...")
client.connect("mqtt.eclipseprojects.io", 1883, 60)
client.subscribe("mobiyy/ensar/veri")
client.loop_start()

print("30 saniye boyunca veri bekleniyor...")
time.sleep(30)
client.loop_stop()
