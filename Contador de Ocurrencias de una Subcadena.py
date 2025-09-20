def contar_ocurrencias(cadena, subcadena):

    
    contador = 0
    longitud_sub = len(subcadena)
    longitud_cadena = len(cadena)

    # Recorremos la cadena principal
    for i in range(longitud_cadena - longitud_sub + 1):
        # Extraemos una porción del mismo tamaño que la subcadena
        segmento = cadena[i:i + longitud_sub]
        if segmento == subcadena:
            contador += 1

    return contador

texto = "ababcabcab"
busqueda = "ab"
print("Ocurrencias:", contar_ocurrencias(texto, busqueda))