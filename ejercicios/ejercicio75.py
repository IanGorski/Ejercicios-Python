# Nivel 9
# Ejercicio 75: Implementar el algoritmo de ordenamiento por inserción.
def insercion(lista):
    for i in range(1, len(lista)):
        clave = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > clave:
            lista[j+1] = lista[j]
            j -= 1
        lista[j+1] = clave
    return lista
nums = [int(x) for x in input("Números separados por espacio: ").split()]
print(f"Ordenado: {insercion(nums)}")
