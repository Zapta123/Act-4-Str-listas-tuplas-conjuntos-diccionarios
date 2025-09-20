def cifrado_cesar(texto, desplazamiento):
    resultado = ""

    for caracter in texto:
        if 'a' <= caracter <= 'z':
            # Desplazamiento para minúsculas
            nueva = chr((ord(caracter) - ord('a') + desplazamiento) % 26 + ord('a'))
            resultado += nueva
        elif 'A' <= caracter <= 'Z':
            # Desplazamiento para mayúsculas
            nueva = chr((ord(caracter) - ord('A') + desplazamiento) % 26 + ord('A'))
            resultado += nueva
        else:
            # Caracteres no alfabéticos se mantienen igual
            resultado += caracter

    return resultado
