# Nivel 5
# Ejercicio 45: Generar la secuencia de Fibonacci hasta N términos.
n = int(input("Cantidad de términos: "))
seq = [0, 1]
for i in range(2, n):
    seq.append(seq[-1] + seq[-2])
print(seq[:n])
