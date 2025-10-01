# Nivel 6
# Ejercicio 59: Calcular el promedio de los elementos de cada columna en una matriz 3x3.
matriz = []
for i in range(3):
    fila = [float(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
for col in range(3):
    prom = sum(matriz[f][col] for f in range(3)) / 3
    print(f"Promedio columna {col+1}: {prom}")
