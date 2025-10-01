# Nivel 10
# Ejercicio 80: Implementar el algoritmo de búsqueda en anchura (BFS) en un grafo representado como diccionario.
def bfs(grafo, inicio):
    visitados = set([inicio])
    cola = [inicio]
    while cola:
        nodo = cola.pop(0)
        print(nodo, end=' ')
        for vecino in grafo.get(nodo, []):
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(vecino)
grafo = {}
n = int(input("Cantidad de nodos: "))
for _ in range(n):
    nodo = input("Nodo: ")
    vecinos = input("Vecinos separados por espacio: ").split()
    grafo[nodo] = vecinos
inicio = input("Nodo de inicio: ")
bfs(grafo, inicio)
