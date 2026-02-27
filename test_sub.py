import paho.mqtt.client as mqtt
import time

def on_message(client, userdata, msg):
    print(f"Gelen Mesaj: {msg.payload.decode()}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect("test.mosquitto.org", 1883, 60)
client.subscribe("mobiyy/ensar/veri")
client.loop_start()
print("Dinleniyor... (15 saniye)")
time.sleep(15)
client.loop_stop()
