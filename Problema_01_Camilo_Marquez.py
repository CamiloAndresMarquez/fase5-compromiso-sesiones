"""Fase 5, problema 1: clasificación del compromiso por sesión.

Estudiante: Camilo Andrés Márquez González.
Grupo: 213022_446. Curso: Fundamentos de Programación.
Reglas: Anexo 4, Banco de problemas, Fase 5 (UNAD, 2026).
Los datos de ejemplo son ficticios y no representan clientes reales.
"""

import math

# Cada fila contiene [ID del cliente, duración en segundos, clics].
SESIONES = [
    ["C001", 240, 12],
    ["C002", 45, 7],
    ["C003", 120, 5],
    ["C004", 180, 9],
    ["C005", 181, 8],
    ["C006", 60, 3],
    ["C007", 120, 2],
    ["C001", 200, 10],
]


def clasificar_compromiso(duracion, clics):
    """Valida las medidas y devuelve Alto, Bajo o Medio para una sesión."""
    if isinstance(duracion, bool) or not isinstance(duracion, (int, float)):
        raise ValueError("La duración debe ser un número.")
    if not math.isfinite(duracion) or duracion < 0:
        raise ValueError("La duración debe ser finita y no negativa.")
    if isinstance(clics, bool) or not isinstance(clics, int) or clics < 0:
        raise ValueError("Los clics deben ser un entero no negativo.")

    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz):
    """Recorre las sesiones, muestra su clasificación e informa filas inválidas."""
    resultados = []
    print("INFORME DE COMPROMISO POR SESIÓN")
    print(f"{'Sesión':<8}{'ID cliente':<15}{'Compromiso'}")
    for numero, fila in enumerate(matriz, start=1):
        try:
            if not isinstance(fila, (list, tuple)) or len(fila) != 3:
                raise ValueError("La fila debe contener ID, duración y clics.")
            cliente, duracion, clics = fila
            if isinstance(cliente, bool) or not isinstance(cliente, (str, int)):
                raise ValueError("El ID debe ser texto o un entero.")
            if not str(cliente).strip():
                raise ValueError("El ID no puede estar vacío.")
            nivel = clasificar_compromiso(duracion, clics)
            resultados.append([cliente, nivel])
            print(f"{numero:<8}{str(cliente):<15}{nivel}")
        except ValueError as error:
            print(f"Sesión {numero} no procesada: {error}")
    return resultados


if __name__ == "__main__":
    generar_informe(SESIONES)
