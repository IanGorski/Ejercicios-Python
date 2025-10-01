# Nivel 3
# Ejercicio 25: Encontrar el número mayor y menor de una lista ingresada por el usuario.
nums = [float(n) for n in input("Números separados por espacio: ").split()]
print(f"Mayor: {max(nums)}")
print(f"Menor: {min(nums)}")
