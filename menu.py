import pygame
import sys
import subprocess
import game_logic

pygame.init()

ANCHO = 600
ALTO = 680

FONDO = (24, 28, 36)
PANEL = (35, 41, 54)
BORDE = (90, 105, 130)
TEXTO = (240, 244, 248)
RESALTADO = (76, 201, 240)
ACTIVO = (80, 200, 120)
ERROR_COLOR = (255, 92, 92)

# Opciones de colores de fichas: [nombre, color_X, color_O]
OPCIONES_COLOR = [
    ["Rojo y Azul", (255, 92, 92), (76, 201, 240)],
    ["Amarillo y Verde", (250, 204, 21), (74, 222, 128)],
]

ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Tres en Raya - Menu")
reloj = pygame.time.Clock()

fuente_titulo = pygame.font.SysFont("arial", 42, bold=True)
fuente_sub = pygame.font.SysFont("arial", 22, bold=True)
fuente_texto = pygame.font.SysFont("arial", 20)

pantalla_actual = "inicio"  # "inicio", "config_local", "config_red"
modo_juego = ""  # "local", "multijugador"
rol_red = "servidor"  # "servidor", "cliente"

nombre_j1 = "Jugador 1"
nombre_j2 = "Jugador 2"
campo_activo = "j1"  # "j1", "j2"
indice_color = 0  # 0 = Rojo y Azul, 1 = Amarillo y Verde
mensaje_aviso = ""

btn_local = pygame.Rect(150, 230, 300, 60)
btn_multi = pygame.Rect(150, 320, 300, 60)

btn_rol_srv = pygame.Rect(120, 175, 170, 45)
btn_rol_cli = pygame.Rect(310, 175, 170, 45)

caja_j1 = pygame.Rect(130, 275, 340, 42)
caja_j2 = pygame.Rect(130, 365, 340, 42)

btn_color_1 = pygame.Rect(110, 465, 180, 48)
btn_color_2 = pygame.Rect(310, 465, 180, 48)

btn_iniciar = pygame.Rect(175, 550, 250, 55)
btn_volver = pygame.Rect(25, 25, 110, 38)

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                if pantalla_actual != "inicio":
                    pantalla_actual = "inicio"
                    mensaje_aviso = ""
                else:
                    corriendo = False

            elif pantalla_actual in ["config_local", "config_red"]:
                if evento.key == pygame.K_BACKSPACE:
                    if campo_activo == "j1" and (
                        pantalla_actual == "config_local"
                        or (pantalla_actual == "config_red" and rol_red == "servidor")
                    ):
                        nombre_j1 = nombre_j1[:-1]
                    elif campo_activo == "j2" and (
                        pantalla_actual == "config_local"
                        or (pantalla_actual == "config_red" and rol_red == "cliente")
                    ):
                        nombre_j2 = nombre_j2[:-1]
                elif evento.key == pygame.K_RETURN:
                    try:
                        clave_color = (
                            "rojo_azul" if indice_color == 0 else "amarillo_verde"
                        )

                        if modo_juego == "local":
                            n1 = game_logic.validar_nombre(nombre_j1)
                            n2 = game_logic.validar_nombre(nombre_j2)
                            subprocess.Popen(
                                [sys.executable, "interfaz.py", n1, n2, clave_color]
                            )
                        elif modo_juego == "multijugador":
                            if rol_red == "servidor":
                                n1 = game_logic.validar_nombre(nombre_j1)
                                subprocess.Popen(
                                    [
                                        sys.executable,
                                        "interfaz.py",
                                        n1,
                                        "Esperando...",
                                        clave_color,
                                        "X",
                                        "192.168.50.10",
                                    ]
                                )
                            else:
                                n2 = game_logic.validar_nombre(nombre_j2)
                                subprocess.Popen(
                                    [
                                        sys.executable,
                                        "interfaz.py",
                                        "Esperando...",
                                        n2,
                                        clave_color,
                                        "O",
                                        "192.168.50.10",
                                    ]
                                )

                        pygame.quit()
                        sys.exit()
                    except ValueError as error:
                        mensaje_aviso = str(error)
                    except Exception as error:
                        mensaje_aviso = "Error al iniciar: " + str(error)
                else:
                    if len(evento.unicode) > 0 and evento.unicode.isprintable():
                        if campo_activo == "j1" and (
                            pantalla_actual == "config_local"
                            or (
                                pantalla_actual == "config_red"
                                and rol_red == "servidor"
                            )
                        ):
                            nombre_j1 += evento.unicode
                        elif campo_activo == "j2" and (
                            pantalla_actual == "config_local"
                            or (
                                pantalla_actual == "config_red" and rol_red == "cliente"
                            )
                        ):
                            nombre_j2 += evento.unicode

        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            pos = evento.pos

            if pantalla_actual == "inicio":
                if btn_local.collidepoint(pos):
                    modo_juego = "local"
                    pantalla_actual = "config_local"
                    campo_activo = "j1"
                    mensaje_aviso = ""
                elif btn_multi.collidepoint(pos):
                    modo_juego = "multijugador"
                    pantalla_actual = "config_red"
                    campo_activo = "j1" if rol_red == "servidor" else "j2"
                    mensaje_aviso = ""

            elif pantalla_actual in ["config_local", "config_red"]:
                if btn_volver.collidepoint(pos):
                    pantalla_actual = "inicio"
                    mensaje_aviso = ""

                if pantalla_actual == "config_red":
                    if btn_rol_srv.collidepoint(pos):
                        rol_red = "servidor"
                        campo_activo = "j1"
                    elif btn_rol_cli.collidepoint(pos):
                        rol_red = "cliente"
                        campo_activo = "j2"

                if caja_j1.collidepoint(pos) and (
                    pantalla_actual == "config_local"
                    or (pantalla_actual == "config_red" and rol_red == "servidor")
                ):
                    campo_activo = "j1"
                elif caja_j2.collidepoint(pos) and (
                    pantalla_actual == "config_local"
                    or (pantalla_actual == "config_red" and rol_red == "cliente")
                ):
                    campo_activo = "j2"

                if btn_color_1.collidepoint(pos):
                    indice_color = 0
                elif btn_color_2.collidepoint(pos):
                    indice_color = 1

                if btn_iniciar.collidepoint(pos):
                    try:
                        clave_color = (
                            "rojo_azul" if indice_color == 0 else "amarillo_verde"
                        )

                        if modo_juego == "local":
                            n1 = game_logic.validar_nombre(nombre_j1)
                            n2 = game_logic.validar_nombre(nombre_j2)
                            subprocess.Popen(
                                [sys.executable, "interfaz.py", n1, n2, clave_color]
                            )
                        elif modo_juego == "multijugador":
                            if rol_red == "servidor":
                                n1 = game_logic.validar_nombre(nombre_j1)
                                subprocess.Popen(
                                    [
                                        sys.executable,
                                        "interfaz.py",
                                        n1,
                                        "Esperando...",
                                        clave_color,
                                        "X",
                                        "192.168.50.10",
                                    ]
                                )
                            else:
                                n2 = game_logic.validar_nombre(nombre_j2)
                                subprocess.Popen(
                                    [
                                        sys.executable,
                                        "interfaz.py",
                                        "Esperando...",
                                        n2,
                                        clave_color,
                                        "O",
                                        "192.168.50.10",
                                    ]
                                )

                        pygame.quit()
                        sys.exit()
                    except ValueError as error:
                        mensaje_aviso = str(error)
                    except Exception as error:
                        mensaje_aviso = "Error al iniciar: " + str(error)

    ventana.fill(FONDO)

    if pantalla_actual == "inicio":
        titulo = fuente_titulo.render("TRES EN RAYA", True, TEXTO)
        ventana.blit(titulo, titulo.get_rect(center=(ANCHO // 2, 120)))

        sub = fuente_sub.render("Selecciona un modo de juego", True, RESALTADO)
        ventana.blit(sub, sub.get_rect(center=(ANCHO // 2, 175)))

        pygame.draw.rect(ventana, PANEL, btn_local, border_radius=10)
        pygame.draw.rect(ventana, RESALTADO, btn_local, width=2, border_radius=10)
        t_loc = fuente_sub.render("JUGAR LOCAL", True, TEXTO)
        ventana.blit(t_loc, t_loc.get_rect(center=btn_local.center))

        pygame.draw.rect(ventana, PANEL, btn_multi, border_radius=10)
        pygame.draw.rect(ventana, ACTIVO, btn_multi, width=2, border_radius=10)
        t_mul = fuente_sub.render("MULTIJUGADOR (RED)", True, TEXTO)
        ventana.blit(t_mul, t_mul.get_rect(center=btn_multi.center))

    else:
        pygame.draw.rect(ventana, PANEL, btn_volver, border_radius=8)
        pygame.draw.rect(ventana, BORDE, btn_volver, width=2, border_radius=8)
        t_vol = fuente_texto.render("<- Volver", True, TEXTO)
        ventana.blit(t_vol, t_vol.get_rect(center=btn_volver.center))

        encabezado_txt = (
            "MODO LOCAL" if pantalla_actual == "config_local" else "MODO MULTIJUGADOR"
        )
        enc = fuente_titulo.render(encabezado_txt, True, TEXTO)
        ventana.blit(enc, enc.get_rect(center=(ANCHO // 2, 105)))

        if pantalla_actual == "config_red":
            c_srv = ACTIVO if rol_red == "servidor" else PANEL
            c_cli = ACTIVO if rol_red == "cliente" else PANEL
            pygame.draw.rect(ventana, c_srv, btn_rol_srv, border_radius=8)
            pygame.draw.rect(ventana, BORDE, btn_rol_srv, width=2, border_radius=8)
            pygame.draw.rect(ventana, c_cli, btn_rol_cli, border_radius=8)
            pygame.draw.rect(ventana, BORDE, btn_rol_cli, width=2, border_radius=8)

            ts = fuente_texto.render("Servidor (X)", True, TEXTO)
            tc = fuente_texto.render("Cliente (O)", True, TEXTO)
            ventana.blit(ts, ts.get_rect(center=btn_rol_srv.center))
            ventana.blit(tc, tc.get_rect(center=btn_rol_cli.center))

        if pantalla_actual == "config_local" or (
            pantalla_actual == "config_red" and rol_red == "servidor"
        ):
            lbl1 = fuente_texto.render("Nombre Jugador 1 (X):", True, TEXTO)
            ventana.blit(lbl1, (caja_j1.x, caja_j1.y - 28))
            borde1 = RESALTADO if campo_activo == "j1" else BORDE
            pygame.draw.rect(ventana, PANEL, caja_j1, border_radius=8)
            pygame.draw.rect(ventana, borde1, caja_j1, width=2, border_radius=8)
            txt_j1 = fuente_texto.render(nombre_j1, True, TEXTO)
            ventana.blit(txt_j1, (caja_j1.x + 12, caja_j1.y + 10))

        if pantalla_actual == "config_local" or (
            pantalla_actual == "config_red" and rol_red == "cliente"
        ):
            lbl2 = fuente_texto.render("Nombre Jugador 2 (O):", True, TEXTO)
            ventana.blit(lbl2, (caja_j2.x, caja_j2.y - 28))
            borde2 = RESALTADO if campo_activo == "j2" else BORDE
            pygame.draw.rect(ventana, PANEL, caja_j2, border_radius=8)
            pygame.draw.rect(ventana, borde2, caja_j2, width=2, border_radius=8)
            txt_j2 = fuente_texto.render(nombre_j2, True, TEXTO)
            ventana.blit(txt_j2, (caja_j2.x + 12, caja_j2.y + 10))

        lbl_col = fuente_texto.render("Color de fichas (X / O):", True, TEXTO)
        ventana.blit(lbl_col, (110, 432))

        borde_c1 = ACTIVO if indice_color == 0 else BORDE
        borde_c2 = ACTIVO if indice_color == 1 else BORDE

        pygame.draw.rect(ventana, PANEL, btn_color_1, border_radius=8)
        pygame.draw.rect(ventana, borde_c1, btn_color_1, width=3, border_radius=8)
        tc1 = fuente_texto.render("Rojo y Azul", True, TEXTO)
        ventana.blit(tc1, tc1.get_rect(center=btn_color_1.center))

        pygame.draw.rect(ventana, PANEL, btn_color_2, border_radius=8)
        pygame.draw.rect(ventana, borde_c2, btn_color_2, width=3, border_radius=8)
        tc2 = fuente_texto.render("Amarillo y Verde", True, TEXTO)
        ventana.blit(tc2, tc2.get_rect(center=btn_color_2.center))

        pygame.draw.rect(ventana, ACTIVO, btn_iniciar, border_radius=10)
        t_ini = fuente_sub.render("INICIAR PARTIDA", True, (15, 20, 25))
        ventana.blit(t_ini, t_ini.get_rect(center=btn_iniciar.center))

        if mensaje_aviso != "":
            aviso = fuente_texto.render(mensaje_aviso, True, ERROR_COLOR)
            ventana.blit(aviso, aviso.get_rect(center=(ANCHO // 2, 635)))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()
