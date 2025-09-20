def ordenar_por_longitud(lista_palabras):
    # Usamos el método sort con una clave personalizada
    lista_palabras.sort(key=lambda palabra: len(palabra))
    return lista_palabras
palabras = ["sol", "universo", "luz", "estrella", "galaxia"]
ordenadas = ordenar_por_longitud(palabras)
print("Ordenadas por longitud:", ordenadas)
