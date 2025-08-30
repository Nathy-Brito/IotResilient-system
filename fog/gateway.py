"""
Gateway Fog: recebe dados MQTT dos dispositivos Edge, faz pré-processamento e envia para a Cloud via REST API
"""
import json
import requests
import paho.mqtt.client as mqtt

CLOUD_API = "http://localhost:8000/api/data"
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "iot/edge/data"

def on_connect(client, userdata, flags, rc):
    print("Conectado ao broker MQTT com código de resultado " + str(rc))
    client.subscribe(MQTT_TOPIC)

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    print(f"Recebido do Edge: {data}")
    # Pré-processamento simples
    data["processed"] = True
    # Envia para a Cloud
    try:
        r = requests.post(CLOUD_API, json=data)
        print(f"Enviado para Cloud: {r.status_code}")
    except Exception as e:
        print(f"Erro ao enviar para Cloud: {e}")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_forever()
