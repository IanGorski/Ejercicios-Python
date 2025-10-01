# Nivel 4
# Ejercicio 33: Generar una lista con los múltiplos de 3 entre 1 y N.
n = int(input("Hasta qué número: "))
multiplos = [i for i in range(1, n+1) if i % 3 == 0]
print(multiplos)
