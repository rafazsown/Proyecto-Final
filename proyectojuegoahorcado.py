import random
# IMPORTAMOS LA LIBRERIA random PARA QUE SELECCIONE UNA PALABRA ALEATORIA DE LA LISTA

# LISTA DE PALABRAS SEGÚN DIFICULTAD
palabras = {
    #nivel bajo
    "baja" : ["sol", "pan", "uva", "pez"],
    #nivel mediano
    "media" : ["gato", "perro", "casa", "flor"],
    #nivel alto
    "alta" : ["elefante", "computadora", "universidad", "programacion"]
}


# FUNCIÓN DE BÚSQUEDA LINEAL
# Esta función busca si una letra está dentro de la palabra
def busqueda_lineal(lista, letra):
    for elemento in lista:   # Recorremos cada letra de la palabra
        if elemento == letra:
            return True      # Si la encontramos, regresamos True
    return False             # Si no está, regresamos False

# FUNCIÓN PARA DIBUJAR EL AHORCADO

def mostrar_ahorcado(intentos):
    etapas = [
        """
           -----
           |   |
               |
               |
               |
        """,
        """
           -----
           |   |
           O   |
               |
               |
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
        """
    ]
    print(etapas[intentos])  # Mostramos la etapa según los intentos fallidos

# FUNCIÓN PRINCIPAL DEL JUEGO

def jugar():
    print("Bienvenido al Juego del Ahorcado")

    # Elegir nivel de dificultad

    while True:
        dificultad = input("Elige una dificultad (baja, media, alta): ").lower()
        if dificultad in palabras:
            break
        else:
            print("Dificultad no válida. Inténtalo de nuevo.")

    palabra_secreta = random.choice(palabras[dificultad])

    # Convertimos la palabra en lista de letras
    letras_palabra = list(palabra_secreta)

    # Representación de la palabra oculta con guiones
    palabra_oculta = ["_"] * len(palabra_secreta)

    intentos = 0
    max_intentos = 5   # Número máximo de errores permitidos

   # Ciclo del juego
    while intentos <= max_intentos and "_" in palabra_oculta:
        mostrar_ahorcado(intentos)
        print("Palabra: ", " ".join(palabra_oculta)) # Imprime los elementos de la lista como un "string" dejando un espacio de por medio.
        letra = input("Adivina una letra: ").lower()
    
    # Verificador: debe ser una sola letra del alfabeto
        if len(letra) != 1 or not letra.isalpha():
            print("Entrada inválida. Ingresa solo UNA letra del alfabeto.")
            continue  # vuelve al inicio del ciclo
    
    # Usamos búsqueda lineal para verificar si la letra está en la palabra
        if busqueda_lineal(letras_palabra, letra):
            print("¡Bien! La letra está en la palabra.")
            # Reemplazamos los guiones por la letra correcta
            for i in range(len(letras_palabra )):
                if letras_palabra[i] == letra:
                    palabra_oculta[i] = letra
        else:
            print(f"Fallaste X")
            intentos += 1

    # Resultado final
    if "_" not in palabra_oculta:
        print("¡Ganaste! La palabra era:", palabra_secreta)
    else:
        mostrar_ahorcado(intentos)
        print("Perdiste. La palabra era:", palabra_secreta)

# EJECUTAR EL JUEGO EN BUCLE

while True:
    jugar()  # Se ejecuta el juego primero

    # Cuando el juego termina, se le pregunta al usuario si quiere volver a jugar
    while True:
        repetir = input("¿Deseas jugar de nuevo? (si/no): ").lower()

        if repetir == "si":
            break  # Sale de esta pregunta y vuelve a ejecutar jugar()
        elif repetir == "no":
            print("¡Gracias por jugar!")
            exit()  # Termina el programa
        else :
            print("Respuesta inválida. Escribe solo 'si' o 'no'.")