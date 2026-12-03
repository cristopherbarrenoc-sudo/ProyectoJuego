LINEAS_GANADORAS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),  # filas
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),  # columnas
    (0, 4, 8),
    (2, 4, 6),  # diagonales
]


def crear_tablero():
    """Devuelve un tablero vacío: lista de 9 espacios."""
    return [" "] * 9


def validar_nombre(nombre):
    nombre = nombre.strip()
    if nombre.isdigit():
        raise ValueError("Introduzca caracteres válidos (letras)")
    if not (1 <= len(nombre) <= 15):
        raise ValueError("Cantidad inválida de caracteres (1 a 15)")
    return nombre


def validar_jugada(tablero, texto):
    texto = texto.strip()
    if not texto.isdigit():
        raise ValueError("Ingrese un número")
    casilla = int(texto)
    if casilla < 1 or casilla > 9:
        raise ValueError("La casilla está fuera de rango (1-9)")
    if tablero[casilla - 1] != " ":
        raise ValueError("La casilla está ocupada")
    return casilla


def poner_ficha(tablero, casilla, ficha):
    """Coloca la ficha ('X' u 'O') en la casilla (1-9)."""
    tablero[casilla - 1] = ficha


def hay_ganador(tablero, ficha):
    """Devuelve True si la ficha completó alguna línea."""
    for a, b, c in LINEAS_GANADORAS:
        if tablero[a] == ficha and tablero[b] == ficha and tablero[c] == ficha:
            return True
    return False


def tablero_lleno(tablero):
    """Devuelve True si no quedan casillas libres (posible empate)."""
    return " " not in tablero


def cambiar_turno(turno):
    """Devuelve la ficha del siguiente jugador."""
    if turno == "X":
        return "O"
    return "X"


def tablero_a_texto(tablero):
    """Devuelve el tablero como texto de 3 filas, listo para imprimir."""
    filas = []
    for inicio in (0, 3, 6):
        filas.append("|".join(tablero[inicio: inicio + 3]))
    return "\n".join(filas)
