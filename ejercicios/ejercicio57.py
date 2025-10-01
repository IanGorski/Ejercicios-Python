# Nivel 6
# Ejercicio 57: Verificar si un número es perfecto (igual a la suma de sus divisores propios).
num = int(input("Número: "))
suma = sum(i for i in range(1, num) if num % i == 0)
if suma == num:
    print("Es perfecto")
else:
    print("No es perfecto")
