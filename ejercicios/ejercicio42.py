# Nivel 5
# Ejercicio 42: Encontrar el elemento más frecuente en una lista.
nums = input("Números separados por espacio: ").split()
frecuente = max(set(nums), key=nums.count)
print(f"El elemento más frecuente es: {frecuente}")
