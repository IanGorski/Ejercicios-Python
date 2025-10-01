# Nivel 7
# Ejercicio 70: Calcular la cantidad de números primos en una lista.
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
nums = [int(x) for x in input("Números separados por espacio: ").split()]
primos = sum(1 for n in nums if es_primo(n))
print(f"Cantidad de primos: {primos}")
