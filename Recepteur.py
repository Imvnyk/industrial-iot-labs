

import paho.mqtt.client as mqtt

topic = "tp/iiot/iman/temperature"

def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe(topic, qos=1)

def on_message(client, userdata, message):
    print("Message reçu :", message.payload.decode())

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.on_connect = on_connect
client.on_message = on_message

client.connect("test.mosquitto.org", 1883)
client.loop_forever()
