# Nivel 6
# Ejercicio 51: Encontrar todos los divisores de un número entero.
num = int(input("Número: "))
divisores = [i for i in range(1, num+1) if num % i == 0]
print(f"Divisores: {divisores}")
