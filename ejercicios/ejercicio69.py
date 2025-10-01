# Nivel 7
# Ejercicio 69: Encontrar el valor máximo y mínimo de una matriz 3x3.
matriz = []
for i in range(3):
    fila = [float(x) for x in input(f"Fila {i+1}: ").split()]
    matriz.append(fila)
valores = [x for fila in matriz for x in fila]
print(f"Máximo: {max(valores)}")
print(f"Mínimo: {min(valores)}")
