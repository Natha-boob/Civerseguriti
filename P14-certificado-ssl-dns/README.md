# Práctica 14. Certificado SSL en Apache con nombre de dominio

Servidor Apache en Ubuntu con HTTPS usando un certificado autofirmado de OpenSSL y el dominio resuelto en /etc/hosts. Los comandos están en el manual.

## Cómo correrlo

```
sudo apt install apache2
sudo a2enmod ssl
sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout /etc/ssl/private/sitio.key -out /etc/ssl/certs/sitio.crt
sudo a2ensite sitio.conf
sudo systemctl restart apache2
```
