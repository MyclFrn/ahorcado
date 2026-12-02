#importar librerias necesarias
from pwn import *
import random
import json


#Establecer variables
l_usadas = []
intentos = 0

#Leer palabras desde un archivo de texto
with open("palabras.txt", "r", encoding="utf-8") as archivo:
    palabras = [linea.strip() for linea in archivo if linea.strip()]

#Obtenemos una palabra aleatoria de la lista de palabras
def obtener_palabra():
    return random.choice(palabras)

def verificar_letra(letra, palabra, palabra_oculta, intentos):
    #si la letra está en la palabra.
    if letra in palabra:
        #buscamos la letra en toda la palabra
        for i, l in enumerate(palabra):
            #cuando la letra coincide, la reemplazamos en la palabra oculta
            if l == letra:
                palabra_oculta[i] = letra
        return intentos
    #si la letra no está en la palabra
    else:
        #incrementamos el número de intentos
        intentos += 1
        return intentos

def stickman_dibujo(intentos):
    if intentos == 1:
        man.status("+==+ \n  |  |\n     |\n     |\n     |\n     |\n=========")
    elif intentos == 2:
        man.status("+==+ \n  |  |\n  O  |\n     \n     \n    \n=========")
    elif intentos == 3:
        man.status("+==+ \n  |  |\n  O  |\n /  \n     \n   \n=========")
    elif intentos == 4:
        man.status("+==+ \n  |  |\n  O  |\n / \\ \n     \n  \n=========")
    elif intentos == 5:
        man.status("+==+ \n  |  |\n  O  |\n /|\\ \n   \n  \n=========")  
    elif intentos == 6:
        man.status("+==+ \n  |  |\n  O  |\n /|\\ \n /   \n  \n=========")


def obtener_letra():
    while True:
        letra = input("Ingresa una letra: ").upper()
        if len(letra) == 1 and letra.isalpha():
            if letra in l_usadas:
                print("Ya has usado esa letra. Por favor, ingresa otra.")
            else:
                l_usadas.append(letra)
                return letra
        else:
            print("Por favor, ingresa solo una letra.")

if __name__ == "__main__":
    #Iniciamos el juego
    os.system('cls' if os.name == 'nt' else 'clear')
    
    #Obtenemos una palabra aleatoria
    palabra = obtener_palabra()

    #Creamos una lista con guiones bajos para representar la palabra oculta
    palabra_oculta = ["_" for _ in palabra]

    #Comenzamos la interfaz que muestra las letras usadas, la palabra oculta, las vidas restantes y el dibujo del ahorcado
    historial = log.progress("Letras usadas: ")
    pista = log.progress("La palabra oculta es: ")
    man = log.progress("\n")
    man.status("+==+ \n     |\n     |\n     |\n     |\n     |\n=========")
    #Bucle principal del juego
    while "_" in palabra_oculta and intentos < 7:
        historial.status(", ".join(l_usadas))
        pista.status(" ".join(palabra_oculta))
        letra = obtener_letra()
        intentos = verificar_letra(letra, palabra, palabra_oculta, intentos)
        stickman_dibujo(intentos)
    else:
        if intentos != 7:
            print(f"¡Felicidades! Has adivinado la palabra: {palabra}")
        else:
            man.status("+==+ \n  |  |\n  O\n /|\\ |\n / \\ \n    \n=========")
            print(f"Has perdido. La palabra era: {palabra}")

    