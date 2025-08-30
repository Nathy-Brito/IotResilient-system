"""
Simulador de dispositivo IoT (Edge)
Envia dados via MQTT para o gateway Fog
"""
import time
import json
import random
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "iot/edge/data"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

def generate_data():
    return {
        "device_id": "edge-001",
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(30, 60), 2),
        "timestamp": time.time()
    }

if __name__ == "__main__":
    while True:
        data = generate_data()
        client.publish(TOPIC, json.dumps(data))
        print(f"Enviado: {data}")
        time.sleep(5)
