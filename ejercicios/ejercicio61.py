# Nivel 7
# Ejercicio 61: Calcular la matriz transpuesta de una matriz 3x3.
matriz = []
for i in range(3):
    fila = [int(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
transpuesta = [[matriz[j][i] for j in range(3)] for i in range(3)]
print("Transpuesta:")
for fila in transpuesta:
    print(fila)
