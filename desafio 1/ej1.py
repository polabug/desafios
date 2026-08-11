def eliminar_duplicados(lista):
    return list(set(lista))

numeros = [1, 2, 3, 2, 4, 1, 5, 3,12]
resultado = eliminar_duplicados(numeros)
print(resultado)