#Contador de Vocales y Consonantes

def contar_vocales_consonantes(palabra):
    # Definimos las vocales
    vocales = "aeiouAEIOU"
    
    # Inicializamos contadores
    num_vocales = 0
    num_consonantes = 0

    # Recorremos cada letra de la palabra
    for letra in palabra:
        if letra.isalpha(): 
            if letra in vocales:
                num_vocales += 1
            else:
                num_consonantes += 1

    print(f"Vocales: {num_vocales}")
    print(f"Consonantes: {num_consonantes}")