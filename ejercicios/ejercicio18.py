# Nivel 2
# Ejercicio 18: Mostrar los divisores de un número.
n = int(input("Número: "))
divisores = [i for i in range(1, n+1) if n % i == 0]
print(f"Divisores de {n}: {divisores}")
