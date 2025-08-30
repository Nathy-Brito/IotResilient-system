"""
Simulador de sensor IoT usando CoAP (temperatura)
"""
import asyncio
import random
from aiocoap import *

async def main():
    protocol = await Context.create_client_context()
    while True:
        temp = round(random.uniform(20, 100), 2)
        payload = f"{{'device_id': 'edge-coap-001', 'temperature': {temp}}}".encode('utf-8')
        request = Message(code=PUT, payload=payload, uri="coap://localhost/resource/temp")
        response = await protocol.request(request).response
        print(f"Enviado via CoAP: {payload}, resposta: {response.code}")
        await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(main())
