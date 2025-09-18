#!/usr/bin/env python3
"""
Servidor que sirve un cliente HTML por HTTP y expone un endpoint WebSocket en /ws.

HTTP:
- Sirve el archivo `client.html` en la ruta `/`.
WebSocket:
- Punto de conexión en `/ws` que acepta mensajes de texto y responde con un eco.

Instalación:
  pip install aiohttp

Ejecutar:
  python server-websocket-http.py --host 0.0.0.0 --port 8000

El cliente se carga por HTTP en http://<IP>:8000/ y luego hace ws://<IP>:8000/ws
"""

import argparse
import asyncio
import logging
from aiohttp import web

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


async def index(request):
    """Sirve el cliente HTML (archivo estático)."""
    return web.FileResponse('./client.html')


async def websocket_handler(request):
    """Maneja el WebSocket en /ws. Recibe mensajes y responde con eco."""
    ws = web.WebSocketResponse()
    await ws.prepare(request)

    peer = request.remote
    logging.info(f"WS: conexión desde {peer}")

    async for msg in ws:
        if msg.type == web.WSMsgType.TEXT:
            logging.info(f"WS recibido de {peer}: {msg.data}")
            await ws.send_str(f"Servidor (eco): {msg.data}")
        elif msg.type == web.WSMsgType.ERROR:
            logging.error(f'WS error {ws.exception()}')

    logging.info(f"WS: conexión cerrada {peer}")
    return ws


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--host', default='0.0.0.0')
    p.add_argument('--port', type=int, default=8000)
    return p.parse_args()


def main():
    args = parse_args()
    app = web.Application()
    app.router.add_get('/', index)         # HTTP: servir client.html
    app.router.add_get('/ws', websocket_handler)  # WebSocket endpoint

    logging.info(f"Iniciando servidor HTTP+WebSocket en {args.host}:{args.port}")
    web.run_app(app, host=args.host, port=args.port)


if __name__ == '__main__':
    main()
