import random

# Pega aquí tu diccionario libros_paginas = { ... }

def seleccionar_libros(catalogo, objetivo, ascendente=True):
    ordenados = sorted(catalogo.items(), key=lambda par: par[1], reverse=not ascendente)
    seleccionados = []
    total_paginas = 0

    for titulo, paginas in ordenados:
        if total_paginas + paginas <= objetivo:
            seleccionados.append((titulo, paginas))
            total_paginas += paginas

    return seleccionados, total_paginas


def mostrar_resultado(nombre, lista_libros, total_paginas):
    print(f"\n=== Modalidad {nombre} ===")
    print(f"Lista de tuplas: {lista_libros}")
    print(f"Cantidad total de libros: {len(lista_libros)}")
    print(f"Suma total de páginas: {total_paginas}")


objetivo = random.randint(8000, 12000)
print(f"Objetivo anual de páginas: {objetivo}")

maraton, paginas_maraton = seleccionar_libros(libros_paginas, objetivo, ascendente=True)
tochos, paginas_tochos = seleccionar_libros(libros_paginas, objetivo, ascendente=False)

mostrar_resultado("Maratón", maraton, paginas_maraton)
mostrar_resultado("Tochos", tochos, paginas_tochos)
