# Nivel 4
# Ejercicio 38: Calcular el promedio de los elementos de una matriz 3x3.
matriz = []
for i in range(3):
    fila = [float(x) for x in input(f"Fila {i+1} (3 números separados por espacio): ").split()]
    matriz.append(fila)
prom = sum(sum(fila) for fila in matriz) / 9
print(f"El promedio es: {prom}")
