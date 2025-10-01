# Nivel 8
# Ejercicio 71: Implementar una función que invierta una matriz cuadrada NxN in-place.
def invertir_matriz(m):
    n = len(m)
    for i in range(n):
        for j in range(i, n):
            m[i][j], m[j][i] = m[j][i], m[i][j]
    for fila in m:
        fila.reverse()
    return m
n = int(input("Tamaño de la matriz: "))
matriz = []
for i in range(n):
    fila = [int(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
invertida = invertir_matriz(matriz)
print("Matriz invertida:")
for fila in invertida:
    print(fila)
