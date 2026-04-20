from cryptography.hazmat.primitives import hashes

with open("texto.txt", "rb") as f:
    digestTexto = hashes.Hash(hashes.SHA256())
    digestTexto.update(f.read())
    hashTexto = digestTexto.finalize().hex()

with open("variante1.txt", "rb") as f:
    digestVariante1 = hashes.Hash(hashes.SHA256())
    digestVariante1.update(f.read())
    hashVariante1 = digestVariante1.finalize().hex()

with open("variante2.txt", "rb") as f:
    digestVariante2 = hashes.Hash(hashes.SHA256())
    digestVariante2.update(f.read())
    hashVariante2 = digestVariante2.finalize().hex()

with open("variante3.txt", "rb") as f:
    digestVariante3 = hashes.Hash(hashes.SHA256())
    digestVariante3.update(f.read())
    hashVariante3 = digestVariante3.finalize().hex()

with open("variante4.txt", "rb") as f:
    digestVariante4 = hashes.Hash(hashes.SHA256())
    digestVariante4.update(f.read())
    hashVariante4 = digestVariante4.finalize().hex()

print(f"Hash texto: {hashTexto}")
print(f"Hash variante1: {hashVariante1}")
print(f"Hash variante2: {hashVariante2}")
print(f"Hash variante3: {hashVariante3}")
print(f"Hash variante4: {hashVariante4}")

# Texto ingresado por teclado (inciso e)

texto = input("Ingrese un texto: ")

digestTextoTeclado = hashes.Hash(hashes.SHA256())
digestTextoTeclado.update(texto.encode())  
hash_textoTeclado = digestTextoTeclado.finalize().hex()

print("Hash del texto ingresado:", hash_textoTeclado)
