# Nivel 6
# Ejercicio 52: Calcular la suma de los elementos en la diagonal principal de una matriz cuadrada NxN.
n = int(input("Tamaño de la matriz: "))
matriz = []
for i in range(n):
    fila = [int(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
suma = sum(matriz[i][i] for i in range(n))
print(f"Suma diagonal principal: {suma}")
