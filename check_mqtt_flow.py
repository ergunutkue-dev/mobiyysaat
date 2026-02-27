import paho.mqtt.client as mqtt
import time

def on_message(client, userdata, msg):
    print(f"GELEN VERI: {msg.payload.decode()}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
print("EMQX Broker'a baglaniliyor...")
client.connect("broker.emqx.io", 1883, 60)
client.subscribe("mobiyy/ensar/veri")
client.loop_start()

print("15 saniye boyunca veri bekleniyor...")
time.sleep(15)
client.loop_stop()
print("Test bitti.")
