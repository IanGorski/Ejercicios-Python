# Nivel 3
# Ejercicio 26: Calcular el promedio de los números pares de una lista.
nums = [int(n) for n in input("Números separados por espacio: ").split()]
pares = [n for n in nums if n % 2 == 0]
if pares:
    print(f"Promedio de pares: {sum(pares)/len(pares)}")
else:
    print("No hay números pares.")
