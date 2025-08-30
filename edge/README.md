# Edge Layer

- `simulated_device.py`: Simula sensores MQTT (temperatura, umidade, vibração, presença).
- `coap_device.py`: Simula sensor via CoAP (temperatura).
- `actuator.py`: Atuador simulado que reage a eventos críticos.

## Requisitos
- `paho-mqtt` para MQTT
- `aiocoap` para CoAP

## Instalação de dependências
pip install -r requirements.txt
pip install aiocoap
