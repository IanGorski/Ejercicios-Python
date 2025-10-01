# Nivel 4
# Ejercicio 40: Calcular la suma de los números primos entre 1 y N.
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
N = int(input("Hasta qué número: "))
suma = sum(i for i in range(2, N+1) if es_primo(i))
print(f"La suma de primos es: {suma}")
