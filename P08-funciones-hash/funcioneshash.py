import hashlib

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original: ", texto)
print("Hash SHA-1: ", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA-256: ", hash_fijo2)

with open("perro.jpg", "rb") as file:
    perro = file.read()
    hash_perro = hashlib.sha256(perro).hexdigest()
    file.close
print("Hash SHA-256 de perro.jpg: ", hash_perro)

with open("perro2.jpg", "rb") as file:
    perro = file.read()
    hash_perro = hashlib.sha256(perro).hexdigest()
    file.close
print("Hash SHA-256 de perro2.jpg: ", hash_perro)
