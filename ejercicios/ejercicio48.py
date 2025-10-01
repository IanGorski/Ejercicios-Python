# Nivel 5
# Ejercicio 48: Eliminar los elementos duplicados de una lista.
nums = input("Números separados por espacio: ").split()
sin_duplicados = list(dict.fromkeys(nums))
print(sin_duplicados)
