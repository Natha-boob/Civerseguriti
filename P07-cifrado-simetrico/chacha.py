import os 
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_chacha = os.urandom(32)  # Generate a random 256-bit key for ChaCha20
nonce_chacha = os.urandom(16)  # Generate a random 128-bit nonce for ChaCha20
data = "Mensaje a encriptar"
data2 = data.encode("utf-8")  # Convert the string to bytes

cipher_chacha = Cipher(algorithms.ChaCha20(key_chacha, nonce_chacha), None)
encriptado_chacha = cipher_chacha.encryptor()
cifrado_chacha = encriptado_chacha.update(data2) + encriptado_chacha.finalize()

desencriptado_chacha = cipher_chacha.decryptor()
descifrado_chacha = desencriptado_chacha.update(cifrado_chacha) + desencriptado_chacha.finalize()

print("llave:")
print(key_chacha)
print("cifrado:")
print(cifrado_chacha)

print("desencriptado:")
print(descifrado_chacha)