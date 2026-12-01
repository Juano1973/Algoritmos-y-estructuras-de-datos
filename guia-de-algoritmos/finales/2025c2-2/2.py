from grafo import Grafo
from collections import deque


def camino_minimo_colectivo(arr):

    gra = Grafo(es_dirigido=False,vertices_iniciales=[])
    for i in range(0,len(arr)):

        gra.agregar_vertice(f"linea {i}")
        for p in arr[i]:
            if not gra.existe_vertice(p):
                gra.agregar_vertice(p)
            gra.agregar_arista(f"linea {i}",p)


def bfs(grafo: Grafo, origen):

    orden = {origen: 0}
    padre = {origen:None}

    cola = deque()
    cola.append(origen)
    visitados = set()
    visitados.add(origen)
    
    while cola:

        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w in visitados:
                continue
            padre[w] = v
            orden[w] = orden[v] + 1
            cola.append(w)
            visitados.add(w)

    return padre, orden