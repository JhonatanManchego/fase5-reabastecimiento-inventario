"""Fase 5, problema 3: cantidad exacta de reposición por artículo.

Estudiante: Jhonatan Alfonso Manchego. Grupo: 213022_446.
Fuente del enunciado: Anexo 4, Banco de problemas, fase 5 (UNAD).
Los artículos y cantidades son datos ficticios para verificar la solución.
"""

# Cada fila contiene [código, nombre, stock actual, stock mínimo].
INVENTARIO = [
    ["A001", "Cuaderno", 3, 10],
    ["A002", "Lápiz", 12, 10],
    ["A003", "Borrador", 5, 5],
    ["A004", "Regla", 0, 8],
    ["A005", "Carpeta", 9, 15],
    ["A006", "Marcador", 0, 0],
]


def calcular_pedido(stock_actual, stock_minimo):
    """Devuelve las unidades faltantes; ambos stocks deben ser enteros >= 0."""
    for campo, valor in (("Stock actual", stock_actual),
                         ("Stock mínimo", stock_minimo)):
        if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
            raise ValueError(f"{campo}: se requiere un entero no negativo.")
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe(inventario):
    """Muestra cada artículo y su pedido; informa filas inválidas y continúa."""
    resultados = []
    print("INFORME DE REABASTECIMIENTO")
    print(f"{'Código':<10}{'Artículo':<20}{'Cantidad a pedir'}")
    for numero, fila in enumerate(inventario, start=1):
        try:
            if not isinstance(fila, (list, tuple)) or len(fila) != 4:
                raise ValueError("La fila debe contener cuatro datos.")
            codigo, nombre, actual, minimo = fila
            if not isinstance(codigo, str) or not codigo.strip():
                raise ValueError("El código debe ser un texto no vacío.")
            if not isinstance(nombre, str) or not nombre.strip():
                raise ValueError("El nombre debe ser un texto no vacío.")
            pedido = calcular_pedido(actual, minimo)
            resultados.append([codigo.strip(), nombre.strip(), pedido])
            print(f"{codigo.strip():<10}{nombre.strip():<20}{pedido}")
        except ValueError as error:
            print(f"Fila {numero} no procesada: {error}")
    return resultados


if __name__ == "__main__":
    generar_informe(INVENTARIO)
