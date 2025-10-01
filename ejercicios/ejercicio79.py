# Nivel 10
# Ejercicio 79: Implementar el algoritmo de búsqueda en profundidad (DFS) en un grafo representado como diccionario.
def dfs(grafo, inicio, visitados=None):
    if visitados is None:
        visitados = set()
    visitados.add(inicio)
    print(inicio, end=' ')
    for vecino in grafo.get(inicio, []):
        if vecino not in visitados:
            dfs(grafo, vecino, visitados)
grafo = {}
n = int(input("Cantidad de nodos: "))
for _ in range(n):
    nodo = input("Nodo: ")
    vecinos = input("Vecinos separados por espacio: ").split()
    grafo[nodo] = vecinos
inicio = input("Nodo de inicio: ")
dfs(grafo, inicio)
