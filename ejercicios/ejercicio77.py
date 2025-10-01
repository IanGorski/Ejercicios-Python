# Nivel 9
# Ejercicio 77: Implementar el algoritmo de ordenamiento burbuja.
def burbuja(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n-i-1):
            if lista[j] > lista[j+1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    return lista
nums = [int(x) for x in input("Números separados por espacio: ").split()]
print(f"Ordenado: {burbuja(nums)}")
