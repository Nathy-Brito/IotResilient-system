import asyncio
from aiocoap import *
from aiocoap.resource import Resource, Site

class TempResource(Resource):
    async def render_put(self, request):
        print(f"Recebido via CoAP: {request.payload}")
        # Aqui pode-se encaminhar para Cloud ou processar
        return Message(code=CHANGED, payload=b'OK')

async def main():
    root = Site()
    root.add_resource(['resource', 'temp'], TempResource())
    await Context.create_server_context(root)
    await asyncio.get_event_loop().create_future()

if __name__ == "__main__":
    asyncio.run(main())
