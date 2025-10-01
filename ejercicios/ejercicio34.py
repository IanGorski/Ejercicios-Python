# Nivel 4
# Ejercicio 34: Calcular la suma de los elementos de una matriz 3x3 ingresada por el usuario.
matriz = []
for i in range(3):
    fila = [int(x) for x in input(f"Fila {i+1} (3 números separados por espacio): ").split()]
    matriz.append(fila)
suma = sum(sum(fila) for fila in matriz)
print(f"La suma es: {suma}")
