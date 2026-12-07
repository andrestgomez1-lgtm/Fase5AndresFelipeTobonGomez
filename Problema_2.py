# Nombre del estudiante: Andrés Felipe Tobón Gómez
# Grupo: 213022_301
# Profesora: Haddy Yised Moreno Agualimpia
# Programa: Ingeniería de Sistemas

"""Solución estructurada del Problema 2 - Fase 5 (Evaluación Final POA).

Gestiona el menú de un restaurante como una matriz [Nombre, Categoría, Precio base]
con 6 productos en diferentes categorías y aplica un 15 % de descuento cuando el
producto pertenece a una categoría objetivo y supera un umbral de precio base.
"""

from typing import List, Tuple

PORCENTAJE_DESCUENTO = 0.15


def validar_menu(menu: List[List[object]]) -> None:
    """Valida que la matriz del menú cumpla la estructura y tipos básicos."""
    if not isinstance(menu, list) or len(menu) < 6:
        raise ValueError("El menú debe ser una lista con al menos 6 productos.")

    for indice, fila in enumerate(menu, start=1):
        if not isinstance(fila, list) or len(fila) != 3:
            raise ValueError(
                f"Fila {indice} inválida: se espera [Nombre, Categoría, Precio base]."
            )
        nombre, categoria, precio_base = fila
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError(f"Fila {indice}: el nombre del producto no es válido.")
        if not isinstance(categoria, str) or not categoria.strip():
            raise ValueError(f"Fila {indice}: la categoría no es válida.")
        if isinstance(precio_base, bool) or not isinstance(precio_base, (int, float)):
            raise ValueError(f"Fila {indice}: el precio base debe ser numérico.")
        if precio_base < 0:
            raise ValueError(f"Fila {indice}: el precio base no puede ser negativo.")


def calcular_precio_final(
    producto: List[object],
    categoria_objetivo: str,
    umbral_precio: float,
) -> Tuple[float, bool]:
    """Calcula el precio final de un producto y devuelve (precio_final, aplica_promo).

    Aplica 15 % de descuento si el producto pertenece a categoria_objetivo y su
    precio base es estrictamente mayor que umbral_precio.
    """
    if isinstance(umbral_precio, bool) or not isinstance(umbral_precio, (int, float)):
        raise ValueError("El umbral de precio debe ser un valor numérico.")
    if umbral_precio < 0:
        raise ValueError("El umbral de precio no puede ser negativo.")
    if not isinstance(categoria_objetivo, str) or not categoria_objetivo.strip():
        raise ValueError("La categoría objetivo no puede estar vacía.")

    _, categoria, precio_base = producto
    precio_num = float(precio_base)

    cumple_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    supera_umbral = precio_num > float(umbral_precio)

    if cumple_categoria and supera_umbral:
        precio_final = round(precio_num * (1.0 - PORCENTAJE_DESCUENTO), 2)
        return precio_final, True

    return round(precio_num, 2), False


def procesar_menu(
    menu: List[List[object]],
    categoria_objetivo: str,
    umbral_precio: float,
) -> List[dict]:
    """Evalúa todos los productos del menú y retorna una lista con los resultados."""
    validar_menu(menu)
    resultados = []

    for nombre, categoria, precio_base in menu:
        precio_final, aplica_promo = calcular_precio_final(
            [nombre, categoria, precio_base],
            categoria_objetivo,
            umbral_precio,
        )
        resultados.append(
            {
                "nombre": nombre.strip(),
                "categoria": categoria.strip(),
                "precio_base": round(float(precio_base), 2),
                "precio_final": precio_final,
                "aplica_promo": aplica_promo,
            }
        )

    return resultados


def mostrar_reporte(resultados: List[dict], categoria_objetivo: str, umbral_precio: float) -> None:
    """Imprime en consola el reporte detallado del menú tras evaluar la promoción."""
    print("=" * 78)
    print("REPORTE DE PROMOCIÓN DEL MENÚ - PROBLEMA 2")
    print(f"Categoría objetivo: {categoria_objetivo} | Umbral: > ${umbral_precio:,.2f}")
    print("=" * 78)
    print(f"{'Producto':<26} {'Base ($)':>12} {'Final ($)':>14} {'Estado'}")
    print("-" * 78)

    total_promociones = 0
    for item in resultados:
        estado = "Promo 15% aplicada" if item["aplica_promo"] else "Precio base"
        if item["aplica_promo"]:
            total_promociones += 1
        print(
            f"{item['nombre']:<26} "
            f"{item['precio_base']:>12,.2f} "
            f"{item['precio_final']:>14,.2f} "
            f"{estado}"
        )

    print("-" * 78)
    print(f"Total de productos evaluados: {len(resultados)}")
    print(f"Productos con promoción aplicada: {total_promociones}")
    print("=" * 78)


def main() -> None:
    menu_restaurante: List[List[object]] = [
        ["Lomo al Trapo", "Platos Fuertes", 45000],
        ["Sopa de Verduras", "Entradas", 14000],
        ["Pechuga Gratinada", "Platos Fuertes", 32000],
        ["Caldo de Costilla", "Platos Fuertes", 25000],
        ["Jugo Natural de Mora", "Bebidas", 9500],
        ["Flan de Caramelo", "Postres", 12000],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 25000

    try:
        resultados = procesar_menu(menu_restaurante, categoria_objetivo, umbral_precio)
        mostrar_reporte(resultados, categoria_objetivo, umbral_precio)
    except ValueError as error:
        print(f"Error de validación: {error}")


if __name__ == "__main__":
    main()
