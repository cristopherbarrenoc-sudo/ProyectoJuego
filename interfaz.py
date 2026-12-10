import pygame
import sys
import socket
import threading
import math
import array
import game_logic

PALETAS_FICHAS = {
    "rojo_azul": ((255, 92, 92), (76, 201, 240)),
    "amarillo_verde": ((250, 204, 21), (74, 222, 128)),
}


def crear_tono(frecuencia, duracion_seg, volumen=0.35, sample_rate=44100):
    num_muestras = int(sample_rate * duracion_seg)
    muestras = array.array("h")
    for i in range(num_muestras):
        t = i / sample_rate
        # Suavizado al inicio y al final para evitar chasquidos
        envolvente = min(1.0, i / 200.0, (num_muestras - i) / 400.0)
        valor = math.sin(2.0 * math.pi * frecuencia * t) * volumen * envolvente
        muestras.append(int(valor * 32767))
    return pygame.mixer.Sound(buffer=muestras.tobytes())


def iniciar_juego_grafico(
    nombres=None,
    colores=((255, 92, 92), (76, 201, 240)),
    rol=None,  # None = Local | "X" = Servidor | "O" = Cliente
    host="192.168.50.10",
):
    pygame.init()
    sonido_ficha = None
    sonido_ganar = None
    try:
        pygame.mixer.init(frequency=44100, size=-16, channels=1)
        sonido_ficha = crear_tono(520, 0.08, volumen=0.30)
        # Pequeño acorde ascendente para victoria
        n1 = crear_tono(523.25, 0.12, volumen=0.35)  # C5
        n2 = crear_tono(659.25, 0.12, volumen=0.35)  # E5
        n3 = crear_tono(783.99, 0.25, volumen=0.40)  # G5
        sonido_ganar = (n1, n2, n3)
    except pygame.error:
        sonido_ficha = None
        sonido_ganar = None

    if nombres is None:
        nombres = {"X": "Jugador 1", "O": "Jugador 2"}

    nombres_limpios = {
        "X": nombres.get("X", "Jugador 1"),
        "O": nombres.get("O", "Jugador 2"),
    }

    ANCHO, ALTO_TABLERO, ALTO_ARRIBA = 600, 600, 90
    ALTO_TOTAL = ALTO_TABLERO + ALTO_ARRIBA
    TAM_CASILLA = ANCHO // 3

    FONDO, BARRA, LINEAS, TEXTO = (
        (24, 28, 36),
        (35, 41, 54),
        (80, 92, 115),
        (240, 244, 248),
    )
    COLOR_X, COLOR_O = colores[0], colores[1]

    ventana = pygame.display.set_mode((ANCHO, ALTO_TOTAL))
    titulo = "Tres en Raya" if rol is None else f"Tres en Raya - Red ({rol})"
    pygame.display.set_caption(titulo)
    reloj = pygame.time.Clock()

    fuente_estado = pygame.font.SysFont("arial", 22, bold=True)
    fuente_leyenda = pygame.font.SysFont("arial", 16)
    fuente_ficha = pygame.font.SysFont("arial", 110, bold=True)
    fuente_ganador_titulo = pygame.font.SysFont("arial", 46, bold=True)
    fuente_ganador_sub = pygame.font.SysFont("arial", 24, bold=True)

    tablero = game_logic.crear_tablero()
    turno = "X"
    terminado = False
    ganador_info = None
    conectado = rol is None  # En modo local empieza conectado inmediatamente
    sock = None
    mensaje = (
        f"Turno de {nombres_limpios[turno]} ({turno})"
        if rol is None
        else "Conectando..."
    )

    # --- LÓGICA DE RED (Solo se activa si rol es "X" u "O") ---
    def manejar_red():
        nonlocal sock, conectado, turno, terminado, mensaje, ganador_info
        srv = None
        try:
            if rol == "X":
                mensaje = "Esperando jugador 2 (O)..."
                srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                srv.bind(("0.0.0.0", 5000))
                srv.listen(1)
                sock, _ = srv.accept()
                nombres_limpios["O"] = sock.recv(1024).decode()
                sock.sendall(nombres_limpios["X"].encode())
            else:
                mensaje = f"Conectando a {host}..."
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.connect((host, 5000))
                sock.sendall(nombres_limpios["O"].encode())
                nombres_limpios["X"] = sock.recv(1024).decode()

            conectado = True
            mensaje = f"Turno de {nombres_limpios[turno]} ({turno})"

            while not terminado:
                datos = sock.recv(1024).decode()
                if not datos:
                    mensaje = "El rival se desconectó"
                    terminado = True
                    break

                casilla = int(datos.strip())
                rival = "O" if rol == "X" else "X"
                game_logic.poner_ficha(tablero, casilla, rival)
                if sonido_ficha:
                    sonido_ficha.play()

                if game_logic.hay_ganador(tablero, rival):
                    mensaje = f"Gana {nombres_limpios[rival]} ({rival})"
                    ganador_info = f"¡GANÓ {nombres_limpios[rival].upper()} ({rival})!"
                    terminado = True
                    if sonido_ganar:
                        sonido_ganar[0].play()
                        pygame.time.delay(120)
                        sonido_ganar[1].play()
                        pygame.time.delay(120)
                        sonido_ganar[2].play()
                elif game_logic.tablero_lleno(tablero):
                    mensaje = "Empate"
                    ganador_info = "¡EMPATE!"
                    terminado = True
                else:
                    turno = rol
                    mensaje = f"Turno de {nombres_limpios[rol]} ({rol})"
        except (ConnectionResetError, ConnectionAbortedError, OSError):
            if not terminado:
                mensaje = "El rival se desconectó"
                terminado = True
        except Exception as e:
            if not terminado:
                mensaje = f"Error de red: {e}"
                terminado = True
        finally:
            if sock:
                try:
                    sock.close()
                except OSError:
                    pass
            if srv:
                try:
                    srv.close()
                except OSError:
                    pass

    if rol is not None:
        threading.Thread(target=manejar_red, daemon=True).start()

    # --- BUCLE PRINCIPAL DE LA INTERFAZ ---
    corriendo = True
    while corriendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT or (
                evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE
            ):
                corriendo = False

            # Reiniciar con 'R' (solo permitido en modo local)
            if (
                evento.type == pygame.KEYDOWN
                and evento.key == pygame.K_r
                and rol is None
            ):
                tablero = game_logic.crear_tablero()
                turno = "X"
                terminado = False
                ganador_info = None
                mensaje = f"Turno de {nombres_limpios[turno]} ({turno})"

            # Verifica si puede hacer clic (en red exige que turno == rol)
            puede_jugar = conectado and not terminado and (rol is None or turno == rol)

            if (
                evento.type == pygame.MOUSEBUTTONDOWN
                and evento.button == 1
                and puede_jugar
            ):
                x, y = evento.pos
                if y >= ALTO_ARRIBA:
                    fila = (y - ALTO_ARRIBA) // TAM_CASILLA
                    col = x // TAM_CASILLA
                    casilla_num = fila * 3 + col + 1

                    try:
                        casilla_valida = game_logic.validar_jugada(
                            tablero, str(casilla_num)
                        )
                        game_logic.poner_ficha(tablero, casilla_valida, turno)
                        if sonido_ficha:
                            sonido_ficha.play()

                        # Si estamos en red, enviamos la casilla al rival
                        if rol is not None and sock:
                            try:
                                sock.sendall(str(casilla_valida).encode())
                            except OSError:
                                mensaje = "El rival se desconectó"
                                terminado = True

                        if game_logic.hay_ganador(tablero, turno):
                            mensaje = f"Gana {nombres_limpios[turno]} ({turno})"
                            ganador_info = (
                                f"¡GANÓ {nombres_limpios[turno].upper()} ({turno})!"
                            )
                            terminado = True
                            if sonido_ganar:
                                sonido_ganar[0].play()
                                pygame.time.delay(120)
                                sonido_ganar[1].play()
                                pygame.time.delay(120)
                                sonido_ganar[2].play()
                        elif game_logic.tablero_lleno(tablero):
                            mensaje = "Empate"
                            ganador_info = "¡EMPATE!"
                            terminado = True
                        else:
                            turno = game_logic.cambiar_turno(turno)
                            mensaje = f"Turno de {nombres_limpios[turno]} ({turno})"
                    except ValueError as error:
                        mensaje = str(error)

        ventana.fill(FONDO)
        pygame.draw.rect(ventana, BARRA, (0, 0, ANCHO, ALTO_ARRIBA))
        texto_estado = fuente_estado.render(mensaje, True, TEXTO)
        ventana.blit(texto_estado, texto_estado.get_rect(center=(ANCHO // 2, 32)))

        extra = "R: Reiniciar" if rol is None else f"Tú eres: {rol}"
        leyenda = f"(X): {nombres_limpios['X']}   |   (O): {nombres_limpios['O']}   |   {extra}"
        texto_leyenda = fuente_leyenda.render(leyenda, True, (185, 198, 220))
        ventana.blit(texto_leyenda, texto_leyenda.get_rect(center=(ANCHO // 2, 66)))

        for i in range(1, 3):
            pygame.draw.line(
                ventana,
                LINEAS,
                (i * TAM_CASILLA, ALTO_ARRIBA + 15),
                (i * TAM_CASILLA, ALTO_TOTAL - 15),
                6,
            )
            pygame.draw.line(
                ventana,
                LINEAS,
                (15, ALTO_ARRIBA + i * TAM_CASILLA),
                (ANCHO - 15, ALTO_ARRIBA + i * TAM_CASILLA),
                6,
            )

        for indice in range(9):
            ficha = tablero[indice]
            if ficha != " ":
                fila, col = indice // 3, indice % 3
                color_ficha = COLOR_X if ficha == "X" else COLOR_O
                ficha_img = fuente_ficha.render(ficha, True, color_ficha)
                ventana.blit(
                    ficha_img,
                    ficha_img.get_rect(
                        center=(
                            col * TAM_CASILLA + TAM_CASILLA // 2,
                            ALTO_ARRIBA + fila * TAM_CASILLA + TAM_CASILLA // 2,
                        )
                    ),
                )

        # Cartel grande en pantalla cuando hay ganador o empate
        if terminado and ganador_info:
            capa_oscura = pygame.Surface((ANCHO, ALTO_TABLERO), pygame.SRCALPHA)
            capa_oscura.fill((10, 14, 22, 185))
            ventana.blit(capa_oscura, (0, ALTO_ARRIBA))

            cartel = pygame.Rect(45, ALTO_ARRIBA + 185, ANCHO - 90, 210)
            pygame.draw.rect(ventana, (30, 38, 52), cartel, border_radius=16)
            pygame.draw.rect(ventana, (250, 204, 21), cartel, width=4, border_radius=16)

            txt_ganador = fuente_ganador_titulo.render(
                ganador_info, True, (255, 255, 255)
            )
            ventana.blit(
                txt_ganador,
                txt_ganador.get_rect(center=(ANCHO // 2, cartel.centery - 28)),
            )

            sub_texto = (
                "Presiona R para jugar de nuevo"
                if rol is None
                else "Partida finalizada (ESC para salir)"
            )
            txt_sub = fuente_ganador_sub.render(sub_texto, True, (200, 215, 235))
            ventana.blit(
                txt_sub,
                txt_sub.get_rect(center=(ANCHO // 2, cartel.centery + 36)),
            )

        pygame.display.flip()
        reloj.tick(60)

    if sock:
        try:
            sock.close()
        except OSError:
            pass
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    # Argumentos: python interfaz.py "NombreX" "NombreO" "paleta" ["X"|"O"] ["IP"]
    arg_n_x = sys.argv[1] if len(sys.argv) > 1 else "Jugador 1"
    arg_n_o = sys.argv[2] if len(sys.argv) > 2 else "Jugador 2"
    arg_paleta = sys.argv[3] if len(sys.argv) > 3 else "rojo_azul"
    arg_rol = sys.argv[4] if len(sys.argv) > 4 else None
    arg_ip = sys.argv[5] if len(sys.argv) > 5 else "192.168.50.10"

    colores_elegidos = PALETAS_FICHAS.get(arg_paleta, PALETAS_FICHAS["rojo_azul"])
    iniciar_juego_grafico(
        {"X": arg_n_x, "O": arg_n_o}, colores_elegidos, arg_rol, arg_ip
    )
