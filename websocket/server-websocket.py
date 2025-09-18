#!/usr/bin/env python3
"""
Servidor WebSocket simple para comunicación con un cliente HTML.

Características:
- Acepta conexiones entrantes desde navegadores (cliente HTML).
- Recibe mensajes de texto y responde con un eco que incluye la dirección del cliente.

Instrucciones rápidas:
1. Instalar dependencias: pip install websockets
2. Ejecutar: python server-websocket.py --host 0.0.0.0 --port 8765

El cliente HTML debe conectarse a ws://<IP_DEL_SERVIDOR>:8765
"""
import argparse
import asyncio      
import logging
from websockets import serve

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


async def echo_handler(websocket, path=None):
    # `path` se marca como opcional porque versiones recientes de `websockets`
    # llaman al handler con un solo argumento (el protocolo/connection).
    peer = websocket.remote_address
    logging.info(f"Nueva conexión desde {peer}")
    try:
        async for message in websocket:
            logging.info(f"Recibido desde {peer}: {message}")
            response = f"Servidor (eco a {peer}): {message}"
            await websocket.send(response)
            logging.info(f"Enviado a {peer}: {response}")
    except Exception as e:
        logging.warning(f"Conexión con {peer} cerrada: {e}")
    finally:
        logging.info(f"Conexión finalizada: {peer}")


def parse_args():
    p = argparse.ArgumentParser(description="Servidor WebSocket simple para cliente HTML")
    p.add_argument("--host", default="0.0.0.0", help="Host para escuchar (por defecto 0.0.0.0)")
    p.add_argument("--port", type=int, default=8765, help="Puerto para escuchar (por defecto 8765)")
    return p.parse_args()


async def main():
    args = parse_args()
    logging.info(f"Iniciando servidor WebSocket en {args.host}:{args.port}")
    async with serve(echo_handler, args.host, args.port):
        await asyncio.Future()  # run forever


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Servidor detenido por usuario")
