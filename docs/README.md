# IoT Resilient System

Este projeto simula um sistema IoT resiliente e inteligente, distribuído em três camadas (Edge, Fog e Cloud), com foco em interoperabilidade, padrões API, segurança e conceitos do InteliIoT.

## Estrutura
- `edge/`: Simulador de dispositivo IoT (envia dados via MQTT)
- `fog/`: Gateway intermediário (recebe MQTT, processa e envia para Cloud via REST)
- `cloud/`: Backend (API REST para receber e consultar dados)

## Tecnologias
- Python, MQTT, FastAPI, Requests, Paho-MQTT

## Execução
Consulte cada pasta para instruções de execução e dependências.
