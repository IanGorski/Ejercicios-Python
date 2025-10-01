# Nivel 6
# Ejercicio 53: Verificar si una lista está ordenada de menor a mayor.
nums = [float(n) for n in input("Números separados por espacio: ").split()]
if nums == sorted(nums):
    print("La lista está ordenada")
else:
    print("La lista no está ordenada")
