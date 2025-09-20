# Entrada
nombre = input("Escribe tu nombre completo: ")

# Inicializamos variables
iniciales = ""
i = 0
n = len(nombre)

# Recorremos la cadena
while i < n:
    caracter = nombre[i]
    
    # Si es la primera letra o sigue a un espacio, es inicial
    if i == 0 or nombre[i - 1] == " ":
        # Convertimos a mayúscula manualmente si es minúscula
        if 'a' <= caracter <= 'z':
            mayuscula = chr(ord(caracter) - 32)
        else:
            mayuscula = caracter
        iniciales += mayuscula
    
    i += 1
# Salida
print("Iniciales:", iniciales)
