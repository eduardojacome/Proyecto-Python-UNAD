def titulos_filtrados(catalogo_videoteca, categoria, umbral_calificación, año_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen con los filtros:
    - Calificacion mayor o igual al umbral_calificación
    - Año de lanzamiento mayor o igual al año_limite
    """
    Titulos_filtrados = 0

    # Con un ciclo for, recorre el catálogo y cuenta los títulos que cumplen con los filtros
    for titulo, año, calificación, genero in catalogo_videoteca:
        # Verifica si el título cumple con los filtros
        if calificación >= umbral_calificación and año >= año_limite and categoria in genero:
            Titulos_filtrados += 1
    return Titulos_filtrados

def mostrar_catalogo(catalogo):
    """
    Muestra el catálogo que se encuentra en la matriz de películas, mostrando el título, año, calificación y género de cada película.
    """
    print("--------------------- Catálogo de Películas --------------------")
    for indice, (titulo, año, calificación, genero) in enumerate(catalogo, start=1):
        print(f"{indice}. Título: {titulo} Año: {año} | Calificación: {calificación}/10 | Género: {genero}")

def main():
    # Matriz de al menos 7 peliculas
    #[Título, Año de lanzamiento, Calificación(0-10), Género]
    catalogo_videoteca = [
        ["Dune: Parte 2", 2023, 8.5, "Ciencia ficción"],
        ["Avatar: El sentido del agua", 2022, 7.8, "Ciencia ficción"],
        ["El Padrino", 1972, 9.2, "Drama"],
        ["John Wick 4", 2023, 7.7, "Acción"],
        ["Inception", 2010, 8.8, "Ciencia ficción"],
        ["El padrino II", 1974, 9.0, "Drama"],
        ["Los minions", 2015, 7.5, "Animación"]
    ]
    # Criterios de busqueda
    umbral_calificación = float(input("Ingrese la calificación (0-10): "))
    año_limite = int(input("Ingrese el año de lanzamiento (ej. 2020): "))
    categoria = input("Ingrese el género de la película (ej. Ciencia ficción, Drama, Acción, Animación): ")

    mostrar_catalogo(catalogo_videoteca)

    total = titulos_filtrados(catalogo_videoteca, categoria, umbral_calificación, año_limite)

    print("---- Resultado del filtro ----")
    print(f"Criterios del filtro: Calificación >= {umbral_calificación} y Año >= {año_limite}")
    print(f"Total de titulos que cumplen el filtro: {total}")

if __name__ == "__main__":
    main()