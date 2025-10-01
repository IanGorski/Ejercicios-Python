# Nivel 2
# Ejercicio 11: Calcular el factorial de un número ingresado por el usuario.
n = int(input("Ingresa un número: "))
fact = 1
for i in range(1, n+1):
    fact *= i
print(f"El factorial de {n} es {fact}")
