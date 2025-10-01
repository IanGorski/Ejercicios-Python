# Nivel 5
# Ejercicio 50: Calcular el máximo común divisor (MCD) de dos números.
def mcd(a, b):
    while b:
        a, b = b, a % b
    return a
x = int(input("Primer número: "))
y = int(input("Segundo número: "))
print(f"El MCD es: {mcd(x, y)}")
