# Piedra, papel o tijera - jugador vs computadora
# Proyecto de Lógica de Programación

import random  # para que la computadora elija su jugada al azar

print("Bienvenido a Piedra, papel o tijera")

nombreJugador = input("Ingresa tu nombre: ")

numeroRondas = input("\n¿Cuántas rondas quieres jugar? (1, 3, 5 o 10): ")

# solo se permiten 1, 3, 5 o 10 rondas
while numeroRondas != "1" and numeroRondas != "3" and numeroRondas != "5" and numeroRondas != "10":
    numeroRondas = input("Opción no válida, elige 1, 3, 5 o 10: ")

numeroRondas = int(numeroRondas)

victoriasJugador = 0
victoriasComputadora = 0

print("\n¡Comienza la partida!")

# se juega una ronda por cada vuelta del for
for ronda in range(1, numeroRondas + 1):
    hayEmpate = True

    # si hay empate la ronda se repite y no cuenta como completada
    while hayEmpate:
        print("\nRonda", ronda, "de", numeroRondas)

        # la computadora elige primero, pero no se muestra hasta que el jugador elija
        opcionComputadora = random.randint(1, 3)

        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")
        opcionJugador = input("Elige una opción: ")

        # si escribe algo diferente a 1, 2 o 3 se le vuelve a preguntar
        while opcionJugador != "1" and opcionJugador != "2" and opcionJugador != "3":
            opcionJugador = input("Opción no válida, elige 1, 2 o 3: ")

        opcionJugador = int(opcionJugador)

        if opcionJugador == 1:
            jugadaJugador = "Piedra"
        elif opcionJugador == 2:
            jugadaJugador = "Papel"
        else:
            jugadaJugador = "Tijera"

        if opcionComputadora == 1:
            jugadaComputadora = "Piedra"
        elif opcionComputadora == 2:
            jugadaComputadora = "Papel"
        else:
            jugadaComputadora = "Tijera"

        print(nombreJugador + ":", jugadaJugador, "| Computadora:", jugadaComputadora)

        # piedra gana a tijera, papel gana a piedra y tijera gana a papel
        if opcionJugador == opcionComputadora:
            print("Empate, se repite la ronda")
        elif (opcionJugador == 1 and opcionComputadora == 3) or (opcionJugador == 2 and opcionComputadora == 1) or (opcionJugador == 3 and opcionComputadora == 2):
            print("¡Ganaste la ronda!")
            victoriasJugador = victoriasJugador + 1
            hayEmpate = False
        else:
            print("La computadora gana la ronda")
            victoriasComputadora = victoriasComputadora + 1
            hayEmpate = False

    print("Marcador:", nombreJugador, victoriasJugador, "-", victoriasComputadora, "Computadora")

# al terminar las rondas se compara quién ganó más
print("\nResultado final:", nombreJugador, victoriasJugador, "-", victoriasComputadora, "Computadora")
if victoriasJugador > victoriasComputadora:
    print("¡Felicidades", nombreJugador + ", ganaste la partida!")
elif victoriasComputadora > victoriasJugador:
    print("La computadora ganó la partida")
else:
    print("La partida terminó en empate")
