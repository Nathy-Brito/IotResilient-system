"""
Atuador simulado: reage a eventos críticos (ex: temperatura crítica)
"""
import time

def trigger_actuator(event):
    print(f"[ATUADOR] Evento crítico detectado: {event}. Atuador acionado!")

if __name__ == "__main__":
    # Exemplo de teste
    trigger_actuator({"tipo": "temperatura", "valor": 100})
