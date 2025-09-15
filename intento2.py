import random
import sys

# Lista de opciones para el juego
opciones = ["piedra", "papel", "tijera"]

# Función para determinar el ganador
def determinar_ganador(jugador1, jugador2):
    if jugador1 == jugador2:
        return "Empate"
    elif (
        (jugador1 == "piedra" and jugador2 == "tijera") or
        (jugador1 == "papel" and jugador2 == "piedra") or
        (jugador1 == "tijera" and jugador2 == "papel")
    ):
        return "¡Felicidades, ganaste!"
    else:
        return "La computadora gana. ¡Intenta de nuevo!"

# Bucle principal del juego
while True:
    usuario = input("Elige una opción (piedra, papel, tijera) o escribe 'salir' para terminar: ").lower()

    # Opción para salir del juego
    if usuario == "salir":
        print("¡Gracias por jugar! Hasta la próxima.")
        sys.exit()

    # Validar la entrada del usuario
    if usuario not in opciones:
        print("Opción no válida. Intenta de nuevo.")
        continue  # Vuelve al inicio del bucle para pedir otra entrada

    # Elección de la computadora
    computadora = random.choice(opciones)
    print(f"La computadora eligió: {computadora}")

    # Determinar el ganador
    resultado = determinar_ganador(usuario, computadora)
    print(resultado)