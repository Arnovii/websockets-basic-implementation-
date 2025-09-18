# Websocket + HTTP example

Esta carpeta contiene una versión que combina HTTP (para servir el cliente) y WebSocket (para la comunicación en tiempo real).

Componentes:
- `server-websocket-http.py`: servidor en Python usando `aiohttp`. Usa HTTP para servir `client.html` y expone el endpoint WebSocket en `/ws`.
- `client.html`: cliente servido por HTTP que conecta al WebSocket en `/ws`.

Dónde se usa HTTP y dónde WebSocket:
- HTTP: se usa para entregar el archivo `client.html` cuando el navegador solicita `/`. Esto es útil porque así el cliente no necesita ser abierto como archivo local (file://) y puedes usar rutas relativas, políticas de origen, o servir otros recursos estáticos.
- WebSocket: se usa en la ruta `/ws`. Tras cargar la página por HTTP, el cliente abre una conexión WebSocket (ws:// o wss://) a `/ws` para enviar/recibir mensajes en tiempo real.

Instalación y ejecución (Windows PowerShell):

```powershell
# (opcional) crear y activar entorno virtual
python -m venv .venv
; .\.venv\Scripts\Activate.ps1

# instalar dependencia
pip install aiohttp

# arrancar el servidor (escucha en 0.0.0.0:8000)
python server-websocket-http.py --host 0.0.0.0 --port 8000
```

Luego, en un navegador, abre:

  http://<IP_DEL_SERVIDOR>:8000/

La página que se sirve por HTTP abrirá el WebSocket hacia `ws://<IP_DEL_SERVIDOR>:8000/ws`.

Notas de seguridad:
- Para conexiones seguras (wss://) necesitas servir la página por HTTPS y configurar TLS en el servidor o usar un proxy (nginx, Caddy) con certificado.
