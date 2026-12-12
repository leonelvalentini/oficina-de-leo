# Alerts only when there is a person
## With the camera you already have
In its app, look for: person (or "human") detection, activity zone and alert schedule. Not every brand has all three.
## With Frigate and Home Assistant
1. Frigate (runs in Docker): https://docs.frigate.video/
2. Mosquitto, the MQTT service that connects them: https://www.home-assistant.io/integrations/mqtt/
3. `frigate-zone.yml`: your zone. `person-alert.yaml`: the alert. Change the names and the schedule.

These are examples to adapt. The full chain was tested in December 2026 with a sample video (Frigate 0.18.4 and Home Assistant 2026.12.2). Test the whole system by walking up to your door.
