# Nivel 6
# Ejercicio 60: Generar una lista con los números primos menores a N.
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
N = int(input("Hasta qué número: "))
primos = [i for i in range(2, N) if es_primo(i)]
print(primos)
