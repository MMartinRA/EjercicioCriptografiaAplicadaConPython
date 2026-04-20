from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
import os

mensaje = b"Expecto PatronumExpecto Patronum"
clave = b"12345678901234567890123456789012"
vectorIVCBC = os.urandom(16)
vectorIVOFB = os.urandom(16)
vectorIVCFB = os.urandom(16)

cipherCBC = Cipher(algorithms.AES(clave), modes.CBC(vectorIVCBC))
cipherOFB = Cipher(algorithms.AES(clave), modes.OFB(vectorIVCBC))
cipherCFB = Cipher(algorithms.AES(clave), modes.CFB(vectorIVCBC))
cipherECB = Cipher(algorithms.AES(clave), modes.ECB())

padder = padding.PKCS7(128).padder()
mensajePadded = padder.update(mensaje) + padder.finalize()

#CBC

encryptorCBC = cipherCBC.encryptor()
mensajeCifradoCBC = encryptorCBC.update(mensajePadded) + encryptorCBC.finalize()

decryptorCBC = cipherCBC.decryptor()
unpadder = padding.PKCS7(128).unpadder()
mensajeDescifradoCBC = unpadder.update(decryptorCBC.update(mensajeCifradoCBC) + decryptorCBC.finalize()) + unpadder.finalize()

#OFB

encryptorOFB = cipherOFB.encryptor()
mensajeCifradoOFB = encryptorOFB.update(mensaje) + encryptorOFB.finalize()

decryptorOFB = cipherOFB.decryptor()
mensajeDescifradoOFB = decryptorOFB.update(mensajeCifradoOFB) + decryptorOFB.finalize()

#CFB

encryptorCFB = cipherCFB.encryptor()
mensajeCifradoCFB = encryptorCFB.update(mensaje) + encryptorCFB.finalize()

decryptorCFB = cipherCFB.decryptor()
mensajeDescifradoCFB = decryptorCFB.update(mensajeCifradoCFB) + decryptorCFB.finalize()

#ECB

encryptorECB = cipherECB.encryptor()
mensajeCifradoECB = encryptorECB.update(mensajePadded) + encryptorECB.finalize()

decryptorECB = cipherECB.decryptor()
unpadder2 = padding.PKCS7(128).unpadder()
mensajeDescifradoECB = unpadder2.update(decryptorECB.update(mensajeCifradoECB) + decryptorECB.finalize()) + unpadder2.finalize()

print(f"¿Los mensajes en todos los modos son iguales al mensaje original?: " + 
      ('Si' if (mensajeDescifradoCBC == mensaje and 
                mensajeDescifradoOFB == mensaje and 
                mensajeDescifradoCFB == mensaje and 
                mensajeDescifradoECB == mensaje) 
       else 'No'))
print(f"Texto plano original: {mensaje.decode()}")
print(f"Clave utilizada: {clave.decode()}")
print(f"IV utilizado en CBC: {vectorIVCBC.hex()}")
print(f"IV utilizado en OFB: {vectorIVCBC.hex()}")
print(f"IV utilizado en CFB: {vectorIVCBC.hex()}")
print(f"Texto cifrado CBC: {mensajeCifradoCBC.hex()}")
print(f"Texto descifrado CBC: {mensajeDescifradoCBC.decode()}")
print(f"Texto cifrado OFB: {mensajeCifradoOFB.hex()}")
print(f"Texto descifrado OFB: {mensajeDescifradoOFB.decode()}")
print(f"Texto cifrado CFB: {mensajeCifradoCFB.hex()}")
print(f"Texto descifrado CFB: {mensajeDescifradoCFB.decode()}")
print(f"Texto cifrado ECB: {mensajeCifradoECB.hex()}")
print(f"Texto descifrado ECB: {mensajeDescifradoECB.decode()}")
print()


 

