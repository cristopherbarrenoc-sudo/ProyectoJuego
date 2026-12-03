import socket

PORT = 5000
HOST = input("IP del servidor(Enter para usar 127.0.0.1): ").strip() or "127.0.0.1"

while True:
    nombreO = input("Introduzca el nombre del jugador 2 (Cliente - O): ")
    if nombreO.isdigit():
        print("Introduzca caracteres válidos (letras): ")
    elif not (1 <= len(nombreO) <= 15):
        print("Cantidad inválida de caracteres")
    else:
        break


def pedir_casilla(cliente):
    while True:
        casilla = input("Tu_turno(O), ingrese una casilla de (1-9): ").strip()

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
    print("Esperando la jugada del jugador 1 (X): ")

    while True:
        datos = cliente.recv(1024).decode()

        if not datos:
            print("El servidor cerró la conexión")
            break

        if "Tablero\n" in datos:
            tablero = datos.split("Tablero\n")[1]
            tablero = tablero.split("Tu_turno")[0].split("Fin|")[0]
            print("\n" + tablero + "\n")

        if "Tu_turno" in datos:
            pedir_casilla(cliente)

        if "Fin|" in datos:
            print(datos.split("Fin|")[1])
            break

        if "Tu_turno" not in datos and "Fin|" not in datos:
            print("Esperando al otro jugador...")

except ConnectionRefusedError:
    print("No se pudo conectar: encienda el servidor")
except (ConnectionResetError, BrokenPipeError):
    print("Se perdió la conexión con el servidor")
finally:
    cliente.close()
