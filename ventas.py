"""
Procesamiento y análisis de ventas de una tienda.

Lee el archivo ventas.csv con csv.DictReader, muestra los registros con
PrettyTable y calcula estadísticas usando acumuladores, contadores y listas
(sin Pandas ni NumPy).
"""

import csv
from prettytable import PrettyTable

ARCHIVO_CSV = "ventas.csv"


def leer_ventas(ruta):
    """Lee el CSV con DictReader y devuelve una lista de diccionarios."""
    ventas = []
    with open(ruta, mode="r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            ventas.append(fila)
    return ventas


def mostrar_tabla(ventas):
    """Muestra los registros de ventas con PrettyTable."""
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Producto", "Categoría", "Precio", "Cantidad", "Subtotal"]
    tabla.align["Producto"] = "l"
    tabla.align["Categoría"] = "l"
    tabla.align["Precio"] = "r"
    tabla.align["Cantidad"] = "r"
    tabla.align["Subtotal"] = "r"

    for venta in ventas:
        precio = float(venta["precio"])
        cantidad = int(venta["cantidad"])
        tabla.add_row([
            venta["id_venta"],
            venta["producto"],
            venta["categoria"],
            f"{precio:,.2f}",
            cantidad,
            f"{precio * cantidad:,.2f}",
        ])

    print("\nREGISTROS DE VENTAS")
    print(tabla)


def analizar_ventas(ventas):
    """Calcula las métricas usando contadores, acumuladores y listas."""
    total_ventas = 0          # contador
    total_unidades = 0        # acumulador de unidades
    monto_total = 0.0         # acumulador de dinero
    suma_precios = 0.0        # acumulador para el promedio
    precios = []              # lista para min() y max()

    for venta in ventas:
        precio = float(venta["precio"])
        cantidad = int(venta["cantidad"])

        total_ventas += 1
        total_unidades += cantidad
        monto_total += precio * cantidad
        suma_precios += precio
        precios.append(precio)

    precio_promedio = suma_precios / total_ventas if total_ventas > 0 else 0.0

    return {
        "total_ventas": total_ventas,
        "total_unidades": total_unidades,
        "monto_total": monto_total,
        "precio_promedio": precio_promedio,
        "precio_minimo": min(precios) if precios else 0.0,
        "precio_maximo": max(precios) if precios else 0.0,
    }


def mostrar_resumen(r):
    """Presenta los resultados en una tabla organizada."""
    tabla = PrettyTable()
    tabla.field_names = ["Indicador", "Valor"]
    tabla.align["Indicador"] = "l"
    tabla.align["Valor"] = "r"

    tabla.add_row(["Cantidad total de ventas registradas", f"{r['total_ventas']:,}"])
    tabla.add_row(["Total de unidades vendidas", f"{r['total_unidades']:,}"])
    tabla.add_row(["Monto total de las ventas", f"${r['monto_total']:,.2f}"])
    tabla.add_row(["Precio promedio de los productos", f"${r['precio_promedio']:,.2f}"])
    tabla.add_row(["Precio mínimo registrado", f"${r['precio_minimo']:,.2f}"])
    tabla.add_row(["Precio máximo registrado", f"${r['precio_maximo']:,.2f}"])

    print("\nRESUMEN DE VENTAS")
    print(tabla)


def main():
    try:
        ventas = leer_ventas(ARCHIVO_CSV)
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo '{ARCHIVO_CSV}'.")
        return
    except (KeyError, ValueError) as error:
        print(f"Error en el formato del archivo: {error}")
        return

    if not ventas:
        print("El archivo no contiene registros de ventas.")
        return

    try:
        mostrar_tabla(ventas)
        mostrar_resumen(analizar_ventas(ventas))
    except (KeyError, ValueError) as error:
        print(f"Error en los datos del archivo: {error}")


if __name__ == "__main__":
    main()
