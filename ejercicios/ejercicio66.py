# Nivel 7
# Ejercicio 66: Calcular la suma de los elementos en la diagonal secundaria de una matriz cuadrada NxN.
n = int(input("Tamaño de la matriz: "))
matriz = []
for i in range(n):
    fila = [int(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
suma = sum(matriz[i][n-1-i] for i in range(n))
print(f"Suma diagonal secundaria: {suma}")
