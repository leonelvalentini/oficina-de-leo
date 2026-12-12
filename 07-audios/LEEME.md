# Audio a texto en tu computadora
Necesitas Python 3.10 o más nuevo. Guarda `transcribir.py` y tu audio en una misma carpeta y abre la terminal **en esa carpeta**.

**Linux y Mac** (probado en Linux; en Debian o Ubuntu puede hacer falta `sudo apt install python3-venv`):
```
python3 -m venv voz
voz/bin/pip install faster-whisper "av==16.*"
voz/bin/python transcribir.py audio.ogg
```
**Windows** (mismos pasos, todavía sin probar por nosotros):
```
py -m venv voz
voz\Scripts\pip install faster-whisper "av==16.*"
voz\Scripts\python transcribir.py audio.ogg
```
La primera vez descarga el modelo (alrededor de 1,5 GB). Para uno más liviano, agrega `small` al final.
