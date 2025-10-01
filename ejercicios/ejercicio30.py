# Nivel 3
# Ejercicio 30: Calcular el mínimo común múltiplo (MCM) de dos números.
def mcd(a, b):
    while b:
        a, b = b, a % b
    return a
def mcm(a, b):
    return abs(a*b) // mcd(a, b)
x = int(input("Primer número: "))
y = int(input("Segundo número: "))
print(f"El MCM es: {mcm(x, y)}")
