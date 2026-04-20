from cryptography.hazmat.primitives import hashes

hashEsperado = "944a1e869969dd8a4b64ca5e6ebc209a"

with open("potion_felix1.txt", "rb") as f:
    digestFelix1 = hashes.Hash(hashes.MD5())
    digestFelix1.update(f.read())
    hashFelix1 = digestFelix1.finalize().hex()

with open("potion_felix2.txt", "rb") as f:
    digestFelix2 = hashes.Hash(hashes.MD5())
    digestFelix2.update(f.read())
    hashFelix2 = digestFelix2.finalize().hex()

print(f"Hash esperado (original): {hashEsperado}")
print(f"Hash potion_felix1.txt: {hashFelix1}  {'COINCIDE' if hashFelix1 == hashEsperado else 'NO COINCIDE'}")
print(f"Hash potion_felix2.txt: {hashFelix2}  {'COINCIDE' if hashFelix2 == hashEsperado else 'NO COINCIDE'}")
print()

if hashFelix1 == hashEsperado:
    print("El archivo original es: potion_felix1.txt")
    print("potion_felix2.txt fue modificado")
elif hashFelix2 == hashEsperado:
    print("El archivo original es: potion_felix2.txt")
    print("potion_felix1.txt fue modificado")
else:
    print("Ninguno de los archivos coincide con el hash esperado.")