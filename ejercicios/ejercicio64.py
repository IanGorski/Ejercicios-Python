# Nivel 7
# Ejercicio 64: Calcular el determinante de una matriz 2x2.
matriz = []
for i in range(2):
    fila = [float(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
det = matriz[0][0]*matriz[1][1] - matriz[0][1]*matriz[1][0]
print(f"Determinante: {det}")
