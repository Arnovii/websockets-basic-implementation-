# Servidor y cliente WebSocket (simple)

Este repositorio contiene un servidor WebSocket en Python y un cliente HTML simple.

Archivos:
- `server-websocket.py`: servidor WebSocket usando la librería `websockets`.
- `client.html`: cliente que se conecta al servidor desde el navegador.

Requisitos:
- Python 3.8+
- pip

Instalación:

1. Crear un entorno virtual (opcional pero recomendado):

   python -m venv .venv
   ; .\.venv\Scripts\Activate.ps1

2. Instalar dependencias:

   pip install websockets

Ejecutar el servidor:

1. En el equipo que hará de servidor, averigua su IP de red local (ej. 192.168.1.10).
2. Ejecuta el servidor indicando host y puerto si lo deseas (por defecto escucha en todas las interfaces y puerto 8765):

   python server-websocket.py --host 0.0.0.0 --port 8765

Abrir el cliente desde otro equipo:

1. Copia `client.html` al otro equipo o abrelo con el navegador apuntando al archivo local.
2. En el campo URL del cliente coloca: ws://<IP_DEL_SERVIDOR>:8765 (ej. ws://192.168.1.10:8765) y pulsa "Conectar".

Firewall:

Si usas Windows Defender Firewall en el equipo servidor, asegúrate de permitir el puerto 8765 entrante o crear una regla para Python.

Notas:

- Las conexiones WebSocket desde navegadores usan ws:// o wss://. Si el cliente HTML se sirve por archivo local (file://) o HTTP, ws:// funciona. Para wss:// necesitas HTTPS y certificado.
- Este servidor hace un eco simple de los mensajes. Puedes adaptarlo para lógica específica.
