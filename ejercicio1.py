from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

mensaje = b"Expecto Patronum"
clave = b"12345678901234567890123456789012"
vectorIV = os.urandom(16)
cipher = Cipher(algorithms.AES(clave), modes.CBC(vectorIV))

#inciso a (Cifrar el mensaje: Expecto Patronum, utilizando la clave: 12345678901234567890123456789012)

encryptor = cipher.encryptor()
mensajeCifrado = encryptor.update(mensaje) + encryptor.finalize()

#inciso b ( descifrar el criptograma obtenido y comprobar que el resultado coincide con el texto original.)

decryptor = cipher.decryptor()
mensajeDescifrado = decryptor.update(mensajeCifrado) + decryptor.finalize()
print(f"¿El texto descifrado es igual al texto original?: {'Si' if mensajeDescifrado == mensaje else 'No'}")

# inciso c (Mostrar por pantalla)
print(f"Texto plano original: {mensaje.decode()}")
print(f"Clave utilizada: {clave.decode()}")
print(f"IV utilizado: {vectorIV.hex()}")
print(f"Texto cifrado: {mensajeCifrado.hex()}")
print(f"Texto descifrado: {mensajeDescifrado.decode()}")
print()