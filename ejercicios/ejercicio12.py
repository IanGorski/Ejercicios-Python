# Nivel 2
# Ejercicio 12: Mostrar los primeros N números de la serie de Fibonacci.
n = int(input("¿Cuántos términos de Fibonacci? "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
