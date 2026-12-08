# Práctica 14. Certificado SSL en Apache con nombre de dominio

Servidor Apache en Ubuntu Server con HTTPS usando un certificado real de Let's Encrypt, obtenido con Certbot mediante el reto DNS-01 sobre el subdominio de DuckDNS `doble-ritmo.duckdns.org`. Los detalles están en el manual.

## Cómo correrlo

```
sudo apt update
sudo apt install apache2 certbot python3-certbot-apache -y
sudo certbot certonly --manual --preferred-challenges dns -d doble-ritmo.duckdns.org
# publicar el TXT en https://www.duckdns.org/update?domains=doble-ritmo&token=TOKEN&txt=VALOR&verbose=true
sudo a2enmod ssl
sudo a2ensite practicatls.conf
sudo a2dissite 000-default.conf
sudo apache2ctl configtest
sudo systemctl restart apache2
```

El archivo `practicatls.conf` tiene un VirtualHost en el puerto 80 que redirige a HTTPS y otro en el 443 que usa `fullchain.pem` y `privkey.pem` de `/etc/letsencrypt/live/doble-ritmo.duckdns.org/`.
