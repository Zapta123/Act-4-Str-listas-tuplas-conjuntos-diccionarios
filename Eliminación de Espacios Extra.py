# Entrada
cadena = input("Escribe una frase con espacios extra: ")

# Inicializamos variables
resultado = ""
i = 0
n = len(cadena)
espacio_previo = False

# Recorremos carácter por carácter
while i < n:
    caracter = cadena[i]
    
    if caracter != " ":
        resultado += caracter
        espacio_previo = False
    else:
        if not espacio_previo:
            resultado += " "
            espacio_previo = True
        # Si ya hubo espacio, no agregamos otro
    
    i += 1

# Eliminamos espacios al inicio y al final si los hay
# (sin usar strip, lo hacemos manual)
inicio = 0
while inicio < len(resultado) and resultado[inicio] == " ":
    inicio += 1

fin = len(resultado) - 1
while fin >= 0 and resultado[fin] == " ":
    fin -= 1

# Resultado final
resultado = resultado[inicio:fin+1]

# Salida
print("Frase limpia:")
print(resultado)
