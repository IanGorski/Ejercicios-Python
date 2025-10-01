# Nivel 8
# Ejercicio 74: Implementar el algoritmo de ordenamiento por selección.
def seleccion(lista):
    n = len(lista)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if lista[j] < lista[min_idx]:
                min_idx = j
        lista[i], lista[min_idx] = lista[min_idx], lista[i]
    return lista
nums = [int(x) for x in input("Números separados por espacio: ").split()]
print(f"Ordenado: {seleccion(nums)}")
