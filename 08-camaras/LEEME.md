# Avisos solo si hay una persona
## Con la cámara que ya tienes
En su aplicación busca: detección de personas (o «humanos»), zona de actividad y horario de avisos. No todas las marcas tienen las tres.
## Con Frigate y Home Assistant
1. Frigate (corre en Docker): https://docs.frigate.video/
2. Mosquitto, el servicio MQTT que los conecta: https://www.home-assistant.io/integrations/mqtt/
3. `frigate-zona.yml`: tu zona. `aviso-persona.yaml`: el aviso. Cambia los nombres y el horario.

Son ejemplos para adaptar. La cadena completa se probó en diciembre de 2026 con un video de muestra (Frigate 0.18.4 y Home Assistant 2026.12.2). Prueba el sistema completo caminando hasta tu puerta.
