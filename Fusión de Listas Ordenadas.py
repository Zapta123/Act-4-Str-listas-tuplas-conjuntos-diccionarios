def fusionar_listas_ordenadas(lista1, lista2):
    # Combina ambas listas y las ordena
    lista_fusionada = lista1 + lista2
    lista_fusionada = sorted(lista_fusionada)
    return lista_fusionada
a = [1, 3, 5, 7]
b = [2, 4, 6, 8]

resultado = fusionar_listas_ordenadas(a, b)
print("Lista fusionada:", resultado)
