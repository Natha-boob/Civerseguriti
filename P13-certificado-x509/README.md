# Práctica 13. Certificado X.509 y conexión punto a punto

Genera un certificado X.509 autofirmado con Python (CN = seguridad.com) y lo usa en el servidor TLS.

## Cómo correrlo

```
pip install cryptography
python generar_certificado.py   # crea private.pem, public.pem y certificado.pem
python servidor.py
python cliente2.py   # cambia HOST y PORT por los del servidor
```
