def caesar_encrypt(message, key):
    encrypted_message = ""
    N = 26  # tamaño del alfabeto ingles

    for char in message:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            M = ord(char) - base          
            C = (M + key) % N             
            encrypted_message += chr(C + base)  
        else:
            encrypted_message += char

    return encrypted_message


def caesar_decrypt(message, key):
    decrypted_message = ""
    N = 26

    for char in message:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            C = ord(char) - base         
            M = (C - key) % N             
            decrypted_message += chr(M + base)
        else:
            decrypted_message += char

    return decrypted_message


textoACifrar = input("Ingresa el texto a cifrar: ")
claveCifrado = int(input("Ingresa la clave para cifrar: "))

print("\nPalabra a cifrar:", textoACifrar)
resultado = caesar_encrypt(textoACifrar, claveCifrado)
print("Mensaje cifrado:", resultado)


textoADescifrar = input("\nIngresa el texto a descifrar: ")
claveDescifrado = int(input("Ingresa la clave para descifrar: "))

print("\nPalabra a descifrar:", textoADescifrar)
resultado = caesar_decrypt(textoADescifrar, claveDescifrado)
print("Mensaje descifrado:", resultado)

textoIncisoC = "VOGVCCZRIDLJ"

print("Probando todos los desplazamientos:\n")

for clave in range(1, 26):
    resultado = caesar_decrypt(textoIncisoC, clave)
    print(f"Clave {clave}: {resultado}")