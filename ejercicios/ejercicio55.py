# Nivel 6
# Ejercicio 55: Generar una lista con los cuadrados de los números del 1 al N.
n = int(input("Hasta qué número: "))
cuadrados = [i**2 for i in range(1, n+1)]
print(cuadrados)
