# Nivel 9
# Ejercicio 78: Implementar una función que determine si una matriz cuadrada es simétrica.
def es_simetrica(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            if m[i][j] != m[j][i]:
                return False
    return True
n = int(input("Tamaño de la matriz: "))
matriz = []
for i in range(n):
    fila = [int(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
print("Es simétrica" if es_simetrica(matriz) else "No es simétrica")
