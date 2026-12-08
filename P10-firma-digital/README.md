# Práctica 10. Firma y verificación de documentos

Firma un archivo con la llave privada y verifica la firma con la pública. Hay versión de consola y versión web con Flask.

## Cómo correrlo

```
pip install rsa flask
python llaves.py                     # genera public_key1.pem y private_key1.pem
python encriptamientoAsimetrico.py   # consola
python app.py                        # web en http://127.0.0.1:5000
```
