# Nivel 4
# Ejercicio 32: Calcular la suma de los números impares entre 1 y N.
n = int(input("Hasta qué número: "))
suma = sum(i for i in range(1, n+1) if i % 2 != 0)
print(f"La suma de impares es: {suma}")
