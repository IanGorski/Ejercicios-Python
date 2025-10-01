# Nivel 8
# Ejercicio 73: Implementar una función que calcule la potencia de un número usando recursividad.
def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia(base, exponente-1)
b = float(input("Base: "))
e = int(input("Exponente: "))
print(f"Resultado: {potencia(b, e)}")
