# Nivel 3
# Ejercicio 28: Contar cuántos números impares hay en una lista.
nums = [int(n) for n in input("Números separados por espacio: ").split()]
print(f"Cantidad de impares: {sum(1 for n in nums if n % 2 != 0)}")
