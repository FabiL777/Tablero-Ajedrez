# =============================================================================
#  TABLERO DE AJEDREZ CON MATRICES
#  Estructura de Datos - Universidad Manuela Beltrán
# =============================================================================

# ── PIEZAS (unicode) ──────────────────────────────────────────────────────────
PIEZAS_NEGRAS = {
    'R': '♜', 'N': '♞', 'B': '♝', 'Q': '♛', 'K': '♚', 'P': '♟'
}
PIEZAS_BLANCAS = {
    'R': '♖', 'N': '♘', 'B': '♗', 'Q': '♕', 'K': '♔', 'P': '♙'
}

# ── MATRIZ 8x8 ────────────────────────────────────────────────────────────────
# Cada celda: None = vacía | ('color', 'tipo')
# Fila 0 = fila 8 del tablero (piezas negras)
# Fila 7 = fila 1 del tablero (piezas blancas)

def crear_tablero():
    tablero = [[None] * 8 for _ in range(8)]

    orden = ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']

    # Piezas negras (filas 0 y 1)
    for col in range(8):
        tablero[0][col] = ('negra', orden[col])
        tablero[1][col] = ('negra', 'P')

    # Piezas blancas (filas 6 y 7)
    for col in range(8):
        tablero[6][col] = ('blanca', 'P')
        tablero[7][col] = ('blanca', orden[col])

    return tablero

# ── MOSTRAR TABLERO ───────────────────────────────────────────────────────────

def obtener_simbolo(celda):
    if celda is None:
        return ' '
    color, tipo = celda
    if color == 'negra':
        return PIEZAS_NEGRAS[tipo]
    return PIEZAS_BLANCAS[tipo]

def mostrar_tablero(tablero):
    print()
    print("    A   B   C   D   E   F   G   H")
    print("  ┌───┬───┬───┬───┬───┬───┬───┬───┐")

    for fila in range(8):
        numero = 8 - fila
        fondo_claro = (fila % 2 == 0)
        celdas = []

        for col in range(8):
            simbolo = obtener_simbolo(tablero[fila][col])
            # Casillas claras y oscuras con espaciado uniforme
            if (fila + col) % 2 == 0:
                celdas.append(f" {simbolo} ")   # casilla clara
            else:
                celdas.append(f" {simbolo} ")   # casilla oscura

        print(f"{numero} │" + "│".join(celdas) + "│")

        if fila < 7:
            print("  ├───┼───┼───┼───┼───┼───┼───┼───┤")

    print("  └───┴───┴───┴───┴───┴───┴───┴───┘")
    print("    A   B   C   D   E   F   G   H")
    print()

# ── MOSTRAR MATRIZ INTERNA ────────────────────────────────────────────────────

def mostrar_matriz(tablero):
    print("\nRepresentación de la matriz (8x8):")
    print()
    print(f"  {'':>4}", end="")
    for col in range(8):
        print(f"[{col}]{'':>3}", end="")
    print()

    for fila in range(8):
        print(f"[{fila}]", end=" ")
        for col in range(8):
            celda = tablero[fila][col]
            if celda is None:
                print(f"{'--':>5}", end=" ")
            else:
                color, tipo = celda
                prefijo = 'N' if color == 'negra' else 'B'
                print(f"{prefijo+tipo:>5}", end=" ")
        print()

    print()
    print("  Clave: B=Blanca, N=Negra")
    print("  Tipos: R=Torre, N=Caballo, B=Alfil, Q=Reina, K=Rey, P=Peón")

# ── MAIN ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    tablero = crear_tablero()

    print("=" * 50)
    print("   TABLERO DE AJEDREZ - REPRESENTACIÓN MATRICIAL")
    print("=" * 50)

    print("\n► Tablero visual:")
    mostrar_tablero(tablero)

    print("► Matriz interna (tablero[fila][columna]):")
    mostrar_matriz(tablero)
