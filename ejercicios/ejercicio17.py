# Nivel 2
# Ejercicio 17: Calcular el promedio de una lista de números ingresados por el usuario.
nums = input("Números separados por espacio: ").split()
nums = [float(n) for n in nums]
prom = sum(nums) / len(nums)
print(f"El promedio es: {prom}")
