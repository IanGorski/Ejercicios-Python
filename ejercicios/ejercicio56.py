# Nivel 6
# Ejercicio 56: Calcular la suma de los elementos de cada fila en una matriz 3x3.
matriz = []
for i in range(3):
    fila = [int(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
for idx, fila in enumerate(matriz):
    print(f"Suma de la fila {idx+1}: {sum(fila)}")
