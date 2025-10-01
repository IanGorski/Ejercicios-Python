# Nivel 5
# Ejercicio 41: Calcular el factorial de un número usando recursividad.
def factorial(n):
    return 1 if n == 0 else n * factorial(n-1)
num = int(input("Número: "))
print(f"El factorial es: {factorial(num)}")
