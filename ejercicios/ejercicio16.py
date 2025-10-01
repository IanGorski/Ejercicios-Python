# Nivel 2
# Ejercicio 16: Contar cuántos números pares hay entre 1 y N.
n = int(input("Hasta qué número: "))
pares = sum(1 for i in range(1, n+1) if i % 2 == 0)
print(f"Cantidad de pares: {pares}")
