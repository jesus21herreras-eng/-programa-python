"""
================================================================================
UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Curso: Fundamentos de Programación (213022)
Evaluación Final POA - Fase 5: Problema 2 (Promoción en el Menú del Restaurante)

Autoría del estudiante: Jesús David Herrera Salazar
Código / Grupo: 213022_68
Programa académico: Ingeniería Multimedia
Centro / CEAD: Valledupar
================================================================================
"""

import csv

# ------------------------------------------------------------------------------
# CONSTANTES DE CONFIGURACIÓN DEL NEGOCIO Y AUTORÍA
# ------------------------------------------------------------------------------
ESTUDIANTE = "Jesús David Herrera Salazar"
GRUPO = "213022_68"
PROGRAMA = "Ingeniería Multimedia"
CEAD = "Valledupar"

DESCUENTO_PROMOCION = 0.15            # 15 % de descuento
CATEGORIA_OBJETIVO = "Platos Fuertes" # Categoría elegible para promoción
UMBRAL_PRECIO_BASE = 25000.0          # Umbral de precio base (> $25,000)


# ------------------------------------------------------------------------------
# MÓDULO / FUNCIÓN PARA CALCULAR EL PRECIO FINAL DE UN PRODUCTO
# ------------------------------------------------------------------------------
def calcular_precio_final(categoria: str, precio_base: float) -> float:
    """
    Calcula el precio final de un producto del menú.
    Aplica un 15 % de descuento si pertenece a CATEGORIA_OBJETIVO y su precio
    base es mayor a UMBRAL_PRECIO_BASE; de lo contrario, mantiene el precio base.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO_BASE:
        precio_final = precio_base * (1 - DESCUENTO_PROMOCION)
    else:
        precio_final = precio_base

    return precio_final


# ------------------------------------------------------------------------------
# FUNCIÓN PARA MOSTRAR LA TABLA DEL MENÚ CON PRECIOS FINALES
# ------------------------------------------------------------------------------
def mostrar_tabla_menu(menu: list) -> None:
    """Muestra en consola los 7 productos del menú con precio base y precio final."""
    print("\n" + "=" * 86)
    print(f"MENÚ DEL RESTAURANTE | Estudiante: {ESTUDIANTE} | Grupo: {GRUPO}")
    print(f"Programa: {PROGRAMA} | CEAD: {CEAD}")
    print(
        f"Promoción activa: {DESCUENTO_PROMOCION * 100:.0f}% dto. en "
        f"'{CATEGORIA_OBJETIVO}' con precio base > ${UMBRAL_PRECIO_BASE:,.2f}"
    )
    print("=" * 86)
    print(
        f"{'Opción':<6} | {'Producto':<22} | {'Categoría':<15} | "
        f"{'Precio Base':>12} | {'Precio Final':>12}"
    )
    print("-" * 86)

    for indice in range(len(menu)):
        nombre = menu[indice][0]
        categoria = menu[indice][1]
        precio_base = menu[indice][2]
        precio_final = calcular_precio_final(categoria, precio_base)

        print(
            f"{indice + 1:<6} | {nombre:<22} | {categoria:<15} | "
            f"${precio_base:>11,.2f} | ${precio_final:>11,.2f}"
        )
    print("=" * 86)


# ------------------------------------------------------------------------------
# FUNCIÓN PARA EXPORTAR LA TABLA DEL MENÚ EN FORMATO CSV
# ------------------------------------------------------------------------------
def generar_csv_menu(menu: list, nombre_archivo: str = "tabla_menu_final.csv") -> None:
    """Exporta la tabla del menú con precios base, precios finales y estado en CSV."""
    with open(nombre_archivo, mode="w", newline="", encoding="utf-8-sig") as archivo_csv:
        escritor = csv.writer(archivo_csv, delimiter=";")
        escritor.writerow([
            "Opcion",
            "Nombre del Producto",
            "Categoria",
            "Precio Base",
            "Precio Final",
            "Promocion Aplicada",
        ])

        for indice in range(len(menu)):
            nombre = menu[indice][0]
            categoria = menu[indice][1]
            precio_base = menu[indice][2]
            precio_final = calcular_precio_final(categoria, precio_base)
            estado = "Si (15%)" if precio_final < precio_base else "No"

            escritor.writerow([
                indice + 1,
                nombre,
                categoria,
                f"{precio_base:.2f}",
                f"{precio_final:.2f}",
                estado,
            ])


# ------------------------------------------------------------------------------
# FUNCIÓN PARA GENERAR EL ARCHIVO TXT CON EL RESUMEN A PAGAR
# ------------------------------------------------------------------------------
def generar_txt_resumen_pagar(
    menu: list, cantidades: list, nombre_archivo: str = "resumen_menu_pagar.txt"
) -> str:
    """Genera y retorna el resumen del menú seleccionado y el total a pagar."""
    lineas = []
    lineas.append("=" * 82)
    lineas.append("RESUMEN DE PEDIDO Y TOTAL A PAGAR - RESTAURANTE")
    lineas.append(f"Estudiante: {ESTUDIANTE} | Grupo: {GRUPO}")
    lineas.append(f"Programa: {PROGRAMA} | CEAD: {CEAD}")
    lineas.append("=" * 82)
    lineas.append(
        f"{'Plato':<22} | {'Cant.':>5} | {'P. Base':>11} | "
        f"{'P. Final':>11} | {'Subtotal':>13}"
    )
    lineas.append("-" * 82)

    total_sin_descuento = 0.0
    total_a_pagar = 0.0
    hay_seleccion = False

    for indice in range(len(menu)):
        cant = cantidades[indice]
        if cant > 0:
            hay_seleccion = True
            nombre = menu[indice][0]
            categoria = menu[indice][1]
            precio_base = menu[indice][2]
            precio_final = calcular_precio_final(categoria, precio_base)

            subtotal_base = precio_base * cant
            subtotal_final = precio_final * cant

            total_sin_descuento += subtotal_base
            total_a_pagar += subtotal_final

            lineas.append(
                f"{nombre:<22} | {cant:>5} | ${precio_base:>10,.2f} | "
                f"${precio_final:>10,.2f} | ${subtotal_final:>12,.2f}"
            )

    if not hay_seleccion:
        lineas.append("No se seleccionaron platos en el pedido.")

    ahorro_total = total_sin_descuento - total_a_pagar

    lineas.append("=" * 82)
    lineas.append(f"Subtotal sin promoción : ${total_sin_descuento:,.2f}")
    lineas.append(f"Descuento aplicado     : -${ahorro_total:,.2f}")
    lineas.append(f"TOTAL FINAL A PAGAR    : ${total_a_pagar:,.2f}")
    lineas.append("=" * 82)

    contenido = "\n".join(lineas)

    with open(nombre_archivo, mode="w", encoding="utf-8") as archivo_txt:
        archivo_txt.write(contenido)

    return contenido


# ------------------------------------------------------------------------------
# FUNCIÓN PARA GENERAR EL ARCHIVO TXT CON LA CANTIDAD DE LOS 7 PLATOS
# ------------------------------------------------------------------------------
def generar_txt_cantidad_platos(
    menu: list, cantidades: list, nombre_archivo: str = "cantidad_platos.txt"
) -> str:
    """Genera y retorna el reporte de cantidades pedidas para los 7 platos."""
    lineas = []
    lineas.append("=" * 68)
    lineas.append("REPORTE DE CANTIDADES POR PLATO DEL MENÚ (1 - 7)")
    lineas.append(f"Estudiante: {ESTUDIANTE} | Grupo: {GRUPO} | CEAD: {CEAD}")
    lineas.append("=" * 68)
    lineas.append(f"{'N°':<4} | {'Nombre del Plato':<24} | {'Categoría':<16} | {'Cantidad':>8}")
    lineas.append("-" * 68)

    total_platos = 0
    for indice in range(len(menu)):
        nombre = menu[indice][0]
        categoria = menu[indice][1]
        cant = cantidades[indice]
        total_platos += cant
        lineas.append(f"{indice + 1:<4} | {nombre:<24} | {categoria:<16} | {cant:>8}")

    lineas.append("=" * 68)
    lineas.append(f"TOTAL DE UNIDADES SELECCIONADAS: {total_platos}")
    lineas.append("=" * 68)

    contenido = "\n".join(lineas)

    with open(nombre_archivo, mode="w", encoding="utf-8") as archivo_txt:
        archivo_txt.write(contenido)

    return contenido


# ------------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ------------------------------------------------------------------------------
def main() -> None:
    # Matriz de 7 productos: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Bandeja Paisa", "Platos Fuertes", 34000.0],
        ["Ajiaco Santafereño", "Platos Fuertes", 28000.0],
        ["Arroz con Pollo", "Platos Fuertes", 22000.0],
        ["Jugo de Maracuyá", "Bebidas", 7000.0],
        ["Limonada de Coco", "Bebidas", 9500.0],
        ["Flan de Caramelo", "Postres", 11000.0],
        ["Ensalada César", "Entradas", 18000.0],
    ]

    # Arreglo paralelo para almacenar la cantidad seleccionada de cada uno de los 7 platos
    cantidades = [0] * len(menu)

    # 1. Mostrar la tabla inicial del menú con precios finales aplicados
    mostrar_tabla_menu(menu)

    # 2. Exportar la tabla del menú a CSV
    generar_csv_menu(menu, "tabla_menu_final.csv")
    print("\n[OK] Archivo CSV descargado/generado: 'tabla_menu_final.csv'")

    # 3. Selección interactiva de platos (1 al 7) y sus cantidades
    print("\n--- SELECCIÓN DE PLATOS DEL MENÚ ---")
    print("Ingrese el número del plato (1 - 7) para agregarlo o 0 para finalizar.")

    while True:
        try:
            opcion = int(input("\nSeleccione el número de plato (1-7) o 0 para terminar: "))
            if opcion == 0:
                break
            elif 1 <= opcion <= len(menu):
                plato_elegido = menu[opcion - 1][0]
                cantidad = int(input(f"Ingrese la cantidad para '{plato_elegido}': "))
                if cantidad > 0:
                    cantidades[opcion - 1] += cantidad
                    print(
                        f"-> Agregado: {cantidad} x {plato_elegido} "
                        f"(Acumulado: {cantidades[opcion - 1]})"
                    )
                else:
                    print("Error: La cantidad debe ser mayor a 0.")
            else:
                print(f"Error: Ingrese una opción válida entre 1 y {len(menu)}, o 0 para salir.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")

    # 4. Generar y mostrar resultados en consola y en archivos .txt
    resumen_pagar = generar_txt_resumen_pagar(menu, cantidades, "resumen_menu_pagar.txt")
    reporte_cantidades = generar_txt_cantidad_platos(menu, cantidades, "cantidad_platos.txt")

    print("\n" + reporte_cantidades)
    print("\n" + resumen_pagar)
    print("\n[OK] Archivos generados correctamente en la carpeta del proyecto:")
    print("     1. tabla_menu_final.csv")
    print("     2. resumen_menu_pagar.txt")
    print("     3. cantidad_platos.txt")


if __name__ == "__main__":
    main() 