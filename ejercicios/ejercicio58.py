# Nivel 6
# Ejercicio 58: Contar cuántos números pares hay en una lista.
nums = [int(n) for n in input("Números separados por espacio: ").split()]
pares = sum(1 for n in nums if n % 2 == 0)
print(f"Cantidad de pares: {pares}")
