def es_palindromo(texto):
    # Convertir a string, quitar espacios y pasar a minúsculas
    texto_limpio = str(texto).replace(" ", "").lower()
    return texto_limpio == texto_limpio[::-1]

# Programa principal
entrada = input("Ingresa una palabra, frase o número: ")

if es_palindromo(entrada):
    print(f'"{entrada}" es un palíndromo ✅')
else:
    print(f'"{entrada}" no es un palíndromo ❌')