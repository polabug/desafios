def encontrar_maximo(lista):
    if len(lista) == 0:
        return None
    maximo = lista[0]
    for elemento in lista:
        if elemento > maximo:
            maximo = elemento
    return maximo

def encontrar_minimo(lista):
    if len(lista) == 0:
        return None
    minimo = lista[0]
    for elemento in lista:
        if elemento < minimo:
            minimo = elemento
    return minimo

# Programa principal
numeros = [8, 3, 27, 1, 15, 42, 9]

print(f"Array: {numeros}")
print(f"Valor máximo: {encontrar_maximo(numeros)}")
print(f"Valor mínimo: {encontrar_minimo(numeros)}")

# Segundo programa 
def longitud_cadena(cadena):
    contador = 0
    for caracter in cadena:
        contador += 1
    return contador

# Programa principal
texto = "Parangaricutirimicuaro"
print(f'La cadena "{texto}" tiene {longitud_cadena(texto)} caracteres')