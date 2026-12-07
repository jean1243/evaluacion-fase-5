
# Jean Carlos Sanchez Murillo - Grupo 641
# Fundamentos de Programación - UNAD -
# Solución al Problema 4: Videoteca digital

# Constantes
CALIFICACION_MINIMA = 8
ANIO_MINIMO = 2015

# Matriz de películas
peliculas = [
    ["Interstellar", 2014, 9, "Ciencia ficción"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Avatar", 2009, 8, "Ciencia ficción"],
    ["Dune", 2021, 8, "Ciencia ficción"],
    ["Joker", 2019, 9, "Drama"],
    ["Barbie", 2023, 7, "Comedia"],
    ["Tenet", 2020, 7, "Acción"]
]

# Función para contar las películas
def contar_peliculas(matriz):
    contador = 0

    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= CALIFICACION_MINIMA and anio >= ANIO_MINIMO:
            contador += 1

    return contador


# Programa principal
total = contar_peliculas(peliculas)

print("===== VIDEOTECA DIGITAL =====")
print("Calificación mínima:", CALIFICACION_MINIMA)
print("Año mínimo:", ANIO_MINIMO)
print("Total de películas que cumplen los criterios:", total)