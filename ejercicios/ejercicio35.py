# Nivel 4
# Ejercicio 35: Encontrar el segundo número mayor de una lista.
nums = [float(n) for n in input("Números separados por espacio: ").split()]
nums = list(set(nums))
nums.sort(reverse=True)
if len(nums) > 1:
    print(f"El segundo mayor es: {nums[1]}")
else:
    print("No hay segundo mayor.")
