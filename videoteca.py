def contar_titulos(catalogo, umbral, anio_limite):
    contador = 0
    for pelicula in catalogo:
        anio = pelicula[1]
        calificacion = pelicula[2]
        if calificacion >= umbral and anio >= anio_limite:
            contador = contador + 1
    return contador


catalogo = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Parasite", 2019, 8.5, "Thriller"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Avatar", 2009, 7.9, "Ciencia ficción"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Cars 2", 2011, 6.1, "Animación"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
]

umbral = 8
anio_limite = 2015

total = contar_titulos(catalogo, umbral, anio_limite)
print("Títulos que cumplen ambos criterios:", total)