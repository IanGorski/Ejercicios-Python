# Nivel 8
# Ejercicio 72: Implementar el algoritmo de búsqueda binaria en una lista ordenada.
def busqueda_binaria(lista, objetivo):
    izq, der = 0, len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    return -1
nums = [int(x) for x in input("Lista ordenada: ").split()]
obj = int(input("Elemento a buscar: "))
pos = busqueda_binaria(nums, obj)
if pos != -1:
    print(f"Encontrado en la posición {pos}")
else:
    print("No encontrado")
