# Nivel 7
# Ejercicio 62: Encontrar el subarreglo de suma máxima en una lista de enteros (algoritmo de Kadane).
nums = [int(n) for n in input("Números separados por espacio: ").split()]
max_actual = max_global = nums[0]
for n in nums[1:]:
    max_actual = max(n, max_actual + n)
    if max_actual > max_global:
        max_global = max_actual
print(f"Suma máxima: {max_global}")
