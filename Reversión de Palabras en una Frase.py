#Reversión de Palabras en una Frase

def invertir_palabras(cadena):
    palabras = cadena.split()  
    palabras_invertidas = [palabra[::-1] for palabra in palabras]  
    return ' '.join(palabras_invertidas)  

cadena = "Hola mundo desde Python"
resultado = invertir_palabras(cadena)
print(resultado)  
