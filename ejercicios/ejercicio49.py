# Nivel 5
# Ejercicio 49: Calcular la intersección de dos listas.
l1 = input("Lista 1 (separada por espacio): ").split()
l2 = input("Lista 2 (separada por espacio): ").split()
inter = list(set(l1) & set(l2))
print(f"Intersección: {inter}")
