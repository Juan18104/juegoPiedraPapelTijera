# Piedra, papel o tijera - jugador vs computadora
# Proyecto de Lógica de Programación

import random  # para que la computadora elija su jugada al azar

# tuplas: datos fijos que no cambian durante el juego
jugadasDisponibles = ("Piedra", "Papel", "Tijera")
rondasPermitidas = ("1", "3", "5", "10")

# diccionario: cada jugada y la jugada a la que le gana
leGanaA = {"Piedra": "Tijera", "Papel": "Piedra", "Tijera": "Papel"}

print("Bienvenido a Piedra, papel o tijera")

partidaTerminada = False

# si el jugador abandona, la partida se descarta y se regresa al inicio
while not partidaTerminada:
    nombreJugador = input("\nIngresa tu nombre: ")

    numeroRondas = input("\n¿Cuántas rondas quieres jugar? (1, 3, 5 o 10): ")

    while numeroRondas not in rondasPermitidas:
        numeroRondas = input("Opción no válida, elige 1, 3, 5 o 10: ")

    numeroRondas = int(numeroRondas)

    victoriasJugador = 0
    victoriasComputadora = 0
    rondasCompletadas = 0
    empates = 0
    partidaAbandonada = False

    # lista: guarda lo que pasó en cada ronda para el resumen final
    historialRondas = []

    print("\n¡Comienza la partida!")

    while rondasCompletadas < numeroRondas and not partidaAbandonada:
        print("\nRonda", rondasCompletadas + 1, "de", numeroRondas)
        print("Marcador:", nombreJugador, victoriasJugador, "-", victoriasComputadora, "Computadora")

        hayEmpate = True

        # si hay empate la computadora vuelve a elegir y la ronda no cuenta
        while hayEmpate and not partidaAbandonada:
            jugadaComputadora = random.choice(jugadasDisponibles)

            opcionJugador = ""

            # si no confirma el abandono, vuelve a elegir
            while opcionJugador not in ("1", "2", "3") and not partidaAbandonada:
                print("\n1. Piedra")
                print("2. Papel")
                print("3. Tijera")
                print("4. Abandonar partida")
                opcionJugador = input("Elige una opción: ")

                while opcionJugador not in ("1", "2", "3", "4"):
                    opcionJugador = input("Opción no válida, elige 1, 2, 3 o 4: ")

                if opcionJugador == "4":
                    confirmacion = input("¿Seguro que quieres abandonar? (s/n): ").lower()

                    while confirmacion != "s" and confirmacion != "n":
                        confirmacion = input("Responde s o n: ").lower()

                    if confirmacion == "s":
                        partidaAbandonada = True

            if not partidaAbandonada:
                jugadaJugador = jugadasDisponibles[int(opcionJugador) - 1]

                print(nombreJugador + ":", jugadaJugador, "| Computadora:", jugadaComputadora)

                if jugadaJugador == jugadaComputadora:
                    resultadoRonda = "Empate"
                    empates = empates + 1
                    print("Empate, la ronda se repite y no cuenta")
                elif leGanaA[jugadaJugador] == jugadaComputadora:
                    resultadoRonda = "Gana " + nombreJugador
                    victoriasJugador = victoriasJugador + 1
                    hayEmpate = False
                    print("¡Ganaste la ronda!")
                else:
                    resultadoRonda = "Gana Computadora"
                    victoriasComputadora = victoriasComputadora + 1
                    hayEmpate = False
                    print("La computadora gana la ronda")

                historialRondas.append((rondasCompletadas + 1, jugadaJugador, jugadaComputadora, resultadoRonda))

        if not partidaAbandonada:
            rondasCompletadas = rondasCompletadas + 1

    if partidaAbandonada:
        print("\nPartida descartada, regresas al inicio")
    else:
        partidaTerminada = True

# al terminar las rondas se compara quién tiene más victorias
print()
if victoriasJugador > victoriasComputadora:
    print("¡Felicidades", nombreJugador + ", ganaste la partida!")
elif victoriasComputadora > victoriasJugador:
    print("La computadora ganó la partida")
else:
    print("La partida terminó en empate")

print("\n===== RESULTADO FINAL Y RESUMEN =====")

for numeroRonda, jugadaRegistradaJugador, jugadaRegistradaComputadora, resultadoRegistrado in historialRondas:
    print("Ronda", numeroRonda, "->", jugadaRegistradaJugador, "vs", jugadaRegistradaComputadora, "|", resultadoRegistrado)

print("\nVictorias de", nombreJugador + ":", victoriasJugador)
print("Victorias de la computadora:", victoriasComputadora)
print("Empates:", empates)
