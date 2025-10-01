# Nivel 4
# Ejercicio 39: Contar cuántos números negativos hay en una lista.
nums = [float(n) for n in input("Números separados por espacio: ").split()]
negativos = sum(1 for n in nums if n < 0)
print(f"Cantidad de negativos: {negativos}")
