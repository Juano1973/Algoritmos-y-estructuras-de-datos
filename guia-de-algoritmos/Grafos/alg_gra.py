from grafo import Grafo
from algos_graf import obtener_aristas, UnionFind

class Heap:
    ...

def dijkstra(grafo: Grafo, origen):

    padre = {origen: None}
    dist = {v: float("inf") for v in grafo.obtener_vertices()}

    h = Heap()

    h.Encolar((0,origen))

    while not h.Estavacio():

        _,v = h.Desencolar()
        for w in grafo.adyacentes(v):
            distancia_por_aca = dist[v] + grafo.peso_arista(v,w)
            if distancia_por_aca < dist[w]:
                dist[w] = distancia_por_aca
                padre[w] = v
                h.Encolar((distancia_por_aca,w))

    return padre, dist



def bellam_ford(grafo:Grafo, origen):


    padre = {origen: None}
    dist = {v: float("inf") for v in grafo.obtener_vertices()}

    aristas = obtener_aristas(grafo)

    for i in range(len(grafo.obtener_vertices())):

        cambio = False

        for v , w, peso in aristas:
            distancia_por_aca = dist[v] + grafo.peso_arista(v,w)
            if distancia_por_aca < dist[w]:
                dist[w] = distancia_por_aca
                padre[w] = v
                cambio = True

        if not cambio:
            return padre, dist


    for x,y,z in aristas:
        distancia_por_aca = dist[v] + grafo.peso_arista(x,y)





def prim(grafo: Grafo):


    h = Heap()
    origen = grafo.vertice_aleatorio()
    visitados = set()
    visitados.add(origen)

    for w in grafo.adyacentes(origen):
        h.Encolar(((origen,w),grafo.peso_arista(origen,w)))
    nuevo_grafo = Grafo(es_dirigido=False, vertices_iniciales=grafo.obtener_vertices())


    while not h.Estavacia():

        v,w,p = h.Desencolar()
        
        if w in visitados:
            continue

        nuevo_grafo.agregar_arista(v,w,p)
        visitados.add(w)

        for x in grafo.adyacentes(w):
            if x in visitados:
                continue
            h.Encolar(((w,x),grafo.peso_arista(w,x)))

    return nuevo_grafo



def kruskal(grafo):

    conjuntos = UnionFind(grafo.obtener_vertices())
    ar = sorted(obtener_aristas(grafo))
    nuevo_grafo = Grafo(es_dirigido=False, vertices_iniciales=grafo.obtener_vertces())

    for x,w,p in ar:

        if conjuntos.find(x) == conjuntos.find(w):
            continue

        nuevo_grafo.agregar_arista(x,w,p)

        conjuntos.union(x,w)


    return nuevo_grafo



