# Nivel 5
# Ejercicio 46: Calcular el producto de los elementos de una lista.
nums = [float(n) for n in input("Números separados por espacio: ").split()]
prod = 1
for n in nums:
    prod *= n
print(f"El producto es: {prod}")
