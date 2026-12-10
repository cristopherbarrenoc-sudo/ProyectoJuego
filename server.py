import socket
import time
import game_logic

while True:
    try:
        nombrex = game_logic.validar_nombre(
            input("Introduzca el nombre del jugador 1 (Servidor - X): ")
        )
        print("Bienvenido " + nombrex)
        break
    except ValueError as error:
        print(error)

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(("0.0.0.0", 5000))
servidor.listen(1)
print("Esperando al jugador 2 (Cliente) en el puerto 5000")

conexion, direccion = servidor.accept()
print("Jugador 2 conectado desde:", direccion)

nombreO = conexion.recv(1024).decode()
print("Jugador 2 es:" + nombreO)
conexion.send(("Bienvenido " + nombreO).encode())

nombres = {"X": nombrex, "O": nombreO}
tablero = game_logic.crear_tablero()
turno = "X"
terminada = False

while not terminada:
    print("\n" + game_logic.tablero_a_texto(tablero))
    print("Turno de " + nombres[turno] + " (" + turno + ")")

    if turno == "X":

        while True:
            try:
                casilla = game_logic.validar_jugada(
                    tablero, input("Ingrese una casilla de (1-9): ")
                )
                break
            except ValueError as error:
                print(error)

    else:

        print("Esperando jugada de " + nombreO + " por red")
        conexion.send("Tu_turno".encode())

        while True:
            casilla_recibida = conexion.recv(1024).decode()
            try:
                casilla = game_logic.validar_jugada(tablero, casilla_recibida)
                conexion.send("Flipante".encode())
                break
            except ValueError as error:
                conexion.send(str(error).encode())

    game_logic.poner_ficha(tablero, casilla, turno)
    time.sleep(0.1)
    conexion.send(("Tablero\n" + game_logic.tablero_a_texto(tablero)).encode())

    if game_logic.hay_ganador(tablero, turno):
        print("\n" + game_logic.tablero_a_texto(tablero))
        mensaje_final = "Gana " + nombres[turno]
        print(mensaje_final)
        time.sleep(0.1)
        conexion.send(("Fin|" + mensaje_final).encode())
        terminada = True
    elif game_logic.tablero_lleno(tablero):
        print("\n" + game_logic.tablero_a_texto(tablero))
        mensaje_final = "Empate"
        print(mensaje_final)
        time.sleep(0.1)
        conexion.send(("Fin|" + mensaje_final).encode())
        terminada = True
    else:
        turno = game_logic.cambiar_turno(turno)

conexion.close()
servidor.close()
