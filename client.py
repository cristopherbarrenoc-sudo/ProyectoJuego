import socket
import sys
import game_logic

PORT = 5000
HOST = (
    input("IP del servidor (Enter para usar 192.168.50.10): ").strip()
    or "192.168.50.10"
)

# 1. CAMBIO (Líneas 9-20): Recibe el nombre desde menu.py (sys.argv)
# Si se abre cliente.py directamente sin menú, lo pide por consola usando game_logic.
if len(sys.argv) > 1:
    nombreO = game_logic.validar_nombre(sys.argv[1])
else:
    while True:
        try:
            nombreO = game_logic.validar_nombre(
                input("Introduzca el nombre del jugador 2 (Cliente - O): ")
            )
            break
        except ValueError as error:
            print(error)


def pedir_casilla(cliente):
    while True:
        casilla = input("Tu turno (O), ingrese una casilla de (1-9): ").strip()

        if casilla == "":
            print("No puede estar vacío")
            continue

        cliente.sendall(casilla.encode())
        respuesta = cliente.recv(1024).decode()

        if "Flipante" in respuesta:
            return
        print(respuesta)


cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    cliente.connect((HOST, PORT))

    cliente.sendall(nombreO.encode())
    print(cliente.recv(1024).decode())
    print("Esperando la jugada del jugador 1 (X)...")

    while True:
        datos = cliente.recv(1024).decode()

        if not datos:
            print("El servidor cerró la conexión")
            break

        # 2. CAMBIO (Líneas 55-68): Separa los mensajes usando "|FIN_MSG|"
        # Evita que el tablero y "Tu_turno" o "Fin|" se mezclen en un solo bloque.
        for mensaje in datos.split("|FIN_MSG|"):
            if not mensaje:
                continue

            if mensaje.startswith("Tablero\n"):
                tablero = mensaje.split("Tablero\n")[1]
                print("\n" + tablero + "\n")
                print("Esperando al otro jugador...")

            elif mensaje == "Tu_turno":
                pedir_casilla(cliente)

            elif mensaje.startswith("Fin|"):
                print(mensaje.split("Fin|")[1])
                cliente.close()
                sys.exit()

except ConnectionRefusedError:
    print("No se pudo conectar: encienda el servidor")
except (ConnectionResetError, BrokenPipeError):
    print("Se perdió la conexión con el servidor")
finally:
    cliente.close()
