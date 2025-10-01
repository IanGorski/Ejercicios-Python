# Nivel 7
# Ejercicio 65: Generar una lista con los números de Fibonacci menores a N.
def fib(n):
    seq = [0, 1]
    while seq[-1] + seq[-2] < n:
        seq.append(seq[-1] + seq[-2])
    return seq[:-1] if seq[-1] >= n else seq
N = int(input("Hasta qué número: "))
print(fib(N))
