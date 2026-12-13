# Piedra, papel o tijera

Proyecto integrador de la asignatura **Lógica de Programación**.

**Tema del proyecto integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas.

## Integrantes

- Juan Andrés Asimbaya Rodríguez

## Objetivo del sistema

Desarrollar en Python un juego de piedra, papel o tijera en consola, en el que una persona juega contra la computadora. El sistema permite jugar sin necesitar a otra persona: la computadora elige su jugada al azar y la mantiene oculta para que el juego sea justo, y el programa se encarga de llevar el marcador, controlar los empates y mostrar un resumen al final.

Con este proyecto se aplican los contenidos de la asignatura: variables, operaciones matemáticas y lógicas, estructuras condicionales (`if`, `elif`, `else`), estructuras repetitivas (`while`, `for`), estructuras de datos (tuplas, listas y diccionarios) y funciones, que permiten organizar el código en partes con una tarea clara, como pedir el número de rondas, decidir quién gana la ronda o mostrar el resumen.

## Descripción de funcionalidades

1. **Configurar partida:** el jugador ingresa su nombre y elige cuántas rondas quiere jugar (1, 3, 5 o 10). Las opciones permitidas se guardan en una tupla y, si el jugador escribe otra cosa, el programa vuelve a preguntar.

2. **Comenzar partida:** las victorias del jugador, las de la computadora y las rondas completadas empiezan en 0.

3. **Jugar una ronda:** al inicio de cada ronda se muestra en qué ronda va la partida y el marcador. La computadora elige al azar con el módulo `random` y su jugada queda oculta hasta que el jugador elige piedra, papel o tijera. Después se muestran las dos elecciones.

4. **Decidir quién gana la ronda:** la función `decidirGanadorRonda` usa un diccionario que indica a qué jugada le gana cada una: piedra vence a tijera, tijera vence a papel y papel vence a piedra. Si los dos eligen lo mismo es empate: la ronda se repite y no cuenta.

5. **Abandonar partida:** en cada ronda el jugador puede elegir la opción de abandonar. El programa le pide confirmar; si confirma, la partida se descarta y se regresa al inicio, y si no confirma, sigue jugando.

6. **Ver resultado final y resumen:** cuando se completan todas las rondas, el programa compara las victorias e indica si ganó el jugador, la computadora o si hubo empate. Luego muestra un resumen con lo que pasó en cada ronda, que se fue guardando en una lista, junto con las victorias de cada uno y la cantidad de empates.

## Fecha

13 de diciembre de 2026
