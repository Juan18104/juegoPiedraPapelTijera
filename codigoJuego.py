# Piedra, papel o tijera - jugador vs computadora
# Proyecto de Lógica de Programación

import random  # para que la computadora elija su jugada al azar

# tuplas: datos fijos que no cambian durante el juego
jugadasDisponibles = ("Piedra", "Papel", "Tijera")
rondasPermitidas = ("1", "3", "5", "10")

# diccionario: cada jugada y la jugada a la que le gana
leGanaA = {"Piedra": "Tijera", "Papel": "Piedra", "Tijera": "Papel"}


def pedirNumeroRondas():
    numeroRondas = input("\n¿Cuántas rondas quieres jugar? (1, 3, 5 o 10): ")

    while numeroRondas not in rondasPermitidas:
        numeroRondas = input("Opción no válida, elige 1, 3, 5 o 10: ")

    return int(numeroRondas)


def mostrarProgreso(nombreJugador, rondaActual, numeroRondas, victoriasJugador, victoriasComputadora):
    print("\nRonda", rondaActual, "de", numeroRondas)
    print("Marcador:", nombreJugador, victoriasJugador, "-", victoriasComputadora, "Computadora")


def pedirOpcionJugador():
    print("\n1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Abandonar partida")
    opcionJugador = input("Elige una opción: ")

    while opcionJugador not in ("1", "2", "3", "4"):
        opcionJugador = input("Opción no válida, elige 1, 2, 3 o 4: ")

    return opcionJugador


def confirmarAbandono():
    confirmacion = input("¿Seguro que quieres abandonar? (s/n): ").lower()

    while confirmacion != "s" and confirmacion != "n":
        confirmacion = input("Responde s o n: ").lower()

    return confirmacion == "s"


def decidirGanadorRonda(jugadaJugador, jugadaComputadora):
    if jugadaJugador == jugadaComputadora:
        return "Empate"
    elif leGanaA[jugadaJugador] == jugadaComputadora:
        return "Jugador"
    else:
        return "Computadora"


def mostrarGanadorPartida(nombreJugador, victoriasJugador, victoriasComputadora):
    if victoriasJugador > victoriasComputadora:
        print("\n¡Felicidades", nombreJugador + ", ganaste la partida!")
    elif victoriasComputadora > victoriasJugador:
        print("\nLa computadora ganó la partida")
    else:
        print("\nLa partida terminó en empate")


def mostrarResumen(nombreJugador, historialRondas, victoriasJugador, victoriasComputadora, empates):
    print("\n===== RESULTADO FINAL Y RESUMEN =====")

    for numeroRonda, jugadaRegistradaJugador, jugadaRegistradaComputadora, resultadoRegistrado in historialRondas:
        print("Ronda", numeroRonda, "->", jugadaRegistradaJugador, "vs", jugadaRegistradaComputadora, "|", resultadoRegistrado)

    print("\nVictorias de", nombreJugador + ":", victoriasJugador)
    print("Victorias de la computadora:", victoriasComputadora)
    print("Empates:", empates)


print("Bienvenido a Piedra, papel o tijera")

partidaTerminada = False

# si el jugador abandona, la partida se descarta y se regresa al inicio
while not partidaTerminada:
    nombreJugador = input("\nIngresa tu nombre: ")
    numeroRondas = pedirNumeroRondas()

    victoriasJugador = 0
    victoriasComputadora = 0
    rondasCompletadas = 0
    empates = 0
    partidaAbandonada = False

    # lista: guarda lo que pasó en cada ronda para el resumen final
    historialRondas = []

    print("\n¡Comienza la partida!")

    while rondasCompletadas < numeroRondas and not partidaAbandonada:
        mostrarProgreso(nombreJugador, rondasCompletadas + 1, numeroRondas, victoriasJugador, victoriasComputadora)

        hayEmpate = True

        # si hay empate la computadora vuelve a elegir y la ronda no cuenta
        while hayEmpate and not partidaAbandonada:
            jugadaComputadora = random.choice(jugadasDisponibles)

            opcionJugador = ""

            # si no confirma el abandono, vuelve a elegir
            while opcionJugador not in ("1", "2", "3") and not partidaAbandonada:
                opcionJugador = pedirOpcionJugador()

                if opcionJugador == "4":
                    partidaAbandonada = confirmarAbandono()

            if not partidaAbandonada:
                jugadaJugador = jugadasDisponibles[int(opcionJugador) - 1]
                print(nombreJugador + ":", jugadaJugador, "| Computadora:", jugadaComputadora)

                ganadorRonda = decidirGanadorRonda(jugadaJugador, jugadaComputadora)

                if ganadorRonda == "Empate":
                    resultadoRonda = "Empate"
                    empates = empates + 1
                    print("Empate, la ronda se repite y no cuenta")
                elif ganadorRonda == "Jugador":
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

mostrarGanadorPartida(nombreJugador, victoriasJugador, victoriasComputadora)
mostrarResumen(nombreJugador, historialRondas, victoriasJugador, victoriasComputadora, empates)
