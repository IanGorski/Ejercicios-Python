# Nivel 7
# Ejercicio 68: Calcular el producto escalar de dos vectores de igual longitud.
v1 = [float(x) for x in input("Vector 1: ").split()]
v2 = [float(x) for x in input("Vector 2: ").split()]
if len(v1) == len(v2):
    prod = sum(a*b for a, b in zip(v1, v2))
    print(f"Producto escalar: {prod}")
else:
    print("Los vectores no tienen la misma longitud.")
