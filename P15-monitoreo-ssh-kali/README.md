# Práctica 15. Reconocimiento y monitoreo de intentos de acceso SSH

Kali Linux localiza una máquina Ubuntu Server en la red, revisa sus servicios con nmap y hace intentos de acceso por SSH (fallidos y exitosos). Ubuntu registra esos intentos y los muestra en vivo, con `journalctl` y con una web en Flask (`app.py`) que resume los intentos por IP. Solo en laboratorio.

## Cómo correrlo

En Ubuntu (equipo objetivo):

```
sudo adduser prueba1
sudo journalctl -u ssh -f
sudo apt install -y python3-flask
sudo python3 app.py        # abrir http://IP_FIJA_UBUNTU:5000 desde el anfitrión
```

En Kali (equipo atacante):

```
sudo netdiscover -r 192.168.1.0/24
nmap -sV IP_UBUNTU
ssh fulano@IP_UBUNTU       # intento fallido
ssh prueba1@IP_UBUNTU      # intento exitoso
```
