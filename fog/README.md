# Fog Layer

- `gateway.py`: Recebe dados MQTT, faz pré-processamento e envia para Cloud via REST.
- `coap_server.py`: Servidor CoAP para receber dados de sensores.

## Requisitos
- `paho-mqtt`, `requests` para gateway
- `aiocoap` para CoAP

## Instalação de dependências
pip install -r requirements.txt
pip install aiocoap
