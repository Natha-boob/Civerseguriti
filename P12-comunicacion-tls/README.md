# Práctica 12. Comunicación segura con TLS

La misma conexión de la práctica 11 pero cifrada con TLS (puerto 4001). Con Wireshark se ve que el mensaje viaja como Application Data.

## Cómo correrlo

```
# generar certificado y llave (no se suben al repo)
openssl req -x509 -newkey rsa:2048 -nodes -keyout llave.key -out certificado.crt -days 365 -subj "/CN=localhost"
python servidor.py   # compu servidor
python cliente.py    # compu cliente (cambia HOST por la IP del servidor)
```
