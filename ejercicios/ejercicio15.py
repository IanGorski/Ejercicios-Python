# Nivel 2
# Ejercicio 15: Mostrar la tabla de multiplicar de un número.
n = int(input("Número para la tabla: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n*i}")
