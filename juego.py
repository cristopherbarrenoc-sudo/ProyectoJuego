import game_logic

while True:
    print("1. Jugar │ 2. Salir")
    opcion = input("Ingrese el número de la opción que desea realizar: ")

    if opcion == "1":
        nombres = {}
        for ficha in ("X", "O"):
            while True:
                try:
                    nombres[ficha] = game_logic.validar_nombre(
                        input("Introduzca el nombre del jugador " + ficha + ": ")
                    )
                    print("Bienvenido " + nombres[ficha])
                    break
                except ValueError as error:
                    print(error)

        tablero = game_logic.crear_tablero()
        turno = "X"
        terminada = False

        while not terminada:
            print(game_logic.tablero_a_texto(tablero))
            print("Turno de " + nombres[turno] + " (" + turno + ")")

            while True:
                try:
                    casilla = game_logic.validar_jugada(
                        tablero, input("Ingrese una casilla de (1-9): ")
                    )
                    break
                except ValueError as error:
                    print(error)

            game_logic.poner_ficha(tablero, casilla, turno)

            if game_logic.hay_ganador(tablero, turno):
                print(game_logic.tablero_a_texto(tablero))
                print("Gana " + nombres[turno])
                terminada = True
            elif game_logic.tablero_lleno(tablero):
                print(game_logic.tablero_a_texto(tablero))
                print("Empate")
                terminada = True
            else:
                turno = game_logic.cambiar_turno(turno)

    elif opcion == "2":
        break
    else:
        print("Ingrese una opción válida")
