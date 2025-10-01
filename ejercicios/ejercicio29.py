# Nivel 3
# Ejercicio 29: Calcular el MCD (máximo común divisor) de dos números.
def mcd(a, b):
    while b:
        a, b = b, a % b
    return a
x = int(input("Primer número: "))
y = int(input("Segundo número: "))
print(f"El MCD es: {mcd(x, y)}")
