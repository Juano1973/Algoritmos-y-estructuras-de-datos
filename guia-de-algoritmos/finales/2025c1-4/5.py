from grafo import Grafo
from collections import deque

def insertar_sin_ciclos(grafo:Grafo,arr):

    orden = orden_topologigo(grafo)

    indice = {}
    for i in range(0,len(orden)):
        indice[orden[i]] = i


    for x,y in arr:
        if indice[x] < indice[y]:
            grafo.agregar_arista(x,y)
        else:
            grafo.agregar_arista(y,x)



def orden_topologigo(grafo: Grafo):


    res = []

    cola = deque()
    aristas = {v:0 for v in grafo.obtener_vertices()}

    for v in grafo.obtener_vertices():
        for w in grafo.adyacentes(v):
            aristas[w] += 1


    for v in grafo.obtener_vertices():
        if aristas[v] == 0:
            cola.append(v)


    while cola:

        v = cola.popleft()
        for w in grafo.adyacentes(v):
            aristas[w] -=1
            if aristas[w] == 0:
                cola.append(w)

        res.append(v)


    return res
