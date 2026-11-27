from collections import deque
from grafo import Grafo
from algoritmos_grafo import obtener_aristas,UnionFind


def bfs(grafo, origen):

    padre = {}
    orden = {}
    visitados = set()
    
    padre[origen] = None
    orden[origen] = 0
    visitados.add(origen)

    c = deque()
    c.append(origen)

    while c:

        v = c.popleft()
        for w in grafo.adyacentes(v):

            if w in visitados:
                continue

            padre[w] = v
            orden[w] = orden[v] + 1
            c.append(w)
            visitados.add(w)

    return padre, orden


def dfs(grafo, origen):

    visitados = set()
    padre = {origen:None}
    orden = {origen:0}

    _dfs(grafo,origen,visitados,padre,orden)

    return padre, orden


def _dfs(grafo, v, visitados, padre, orden):

    visitados.add(v)

    for w in grafo.adyacentes(v):
        
        if w in visitados:
            continue

        padre[w] = v
        orden[w] = orden[v] + 1
        _dfs(grafo,w,visitados,padre,orden)


class Heap:
    ...

def dijkstra(grafo: Grafo, origen):

    distancia = {v: float("inf") for v in grafo.obtener_vertices()}
    distancia[origen] = 0

    padre = {origen:None}

    h = Heap()

    h.append((0,origen))

    while not h.EstaVacio():

        _,v = h.Desencolar()

        for w in grafo.adyacentes(v):
            distancia_por_aca = distancia[v] + grafo.peso_arista(v,w)
            if distancia_por_aca < distancia[w]:
                distancia[w] = distancia_por_aca
                padre[w] = v
                h.Encolar((distancia_por_aca,w))


    return padre, distancia


def bellman_ford(grafo: Grafo, origen):


    distancia = {v: float("inf") for v in grafo.obtener_vertices()}
    distancia[origen] = 0
    padre = {origen:None}

    aristas = obtener_aristas()

    for i in range(len(grafo.obtener_vertices())):

        cambio = False
        for v,w,peso in aristas:
            distancia_por_aca = distancia[v] + peso
            if distancia_por_aca < distancia[w]:
                distancia[w] = distancia_por_aca
                padre[w] = v
                cambio = True

        if not cambio:
            return padre,distancia

    for x,y,peso in aristas:
        distancia_por_aca = distancia[v] + peso
        if distancia_por_aca < distancia[w]:
            return None

    return padre, distancia


def prim(grafo: Grafo):


    v = grafo.vertice_aleatorio()
    h = Heap()
    visitados = set()

    for w in grafo.adyacentes(v):
        h.Encolar(((v,w),grafo.peso_arista(v,w)))
    visitados.add(v)

    nuevo_grafo = Grafo(es_dirigido=False,vertices_iniciales=grafo.obtener_vertices())


    while not h.EstaVacio():

        (v,w),peso = h.Desencolar()

        if w in visitados:
            continue

        nuevo_grafo.agregar_arista(v,w,peso)
        visitados.add(w)

        for x in grafo.adyacentes(w):
            if x in visitados:
                continue
            h.Encolar(((w,x),grafo.peso_arista(w,x)))

    return nuevo_grafo

def kruskal(grafo: Grafo):

    aristas = obtener_aristas(grafo)
    aristas_ordenadas = (sorted(aristas))
    conjuntos = UnionFind(grafo.obtener_vertices())
    nuevo_grafo = Grafo(es_dirigido=False,vertices_iniciales=grafo.obtener_vertices())

    for v,w,peso in aristas_ordenadas:

        if conjuntos.find(v) == conjuntos.find(w):
            continue

        nuevo_grafo.agregar_arista(v,w,grafo.peso_arista(v,w))

        conjuntos.union(v,w)


    return nuevo_grafo



def tarjan_cfc(grafo, v, visitados, orden, mas_bajo, pila, apilados, cfcs, contador_global):

    mas_bajo[v] = orden[v] = contador_global[0]

    contador_global[0] += 1
    visitados.add(v)
    pila.apilar(v)
    apilados.add(v)

    for w in grafo.adyacentes(v):

        if w not in visitados:
            tarjan_cfc(grafo, w, visitados, orden, mas_bajo, pila, apilados, cfcs, contador_global)

        if w in apilados:
            mas_bajo[v] = min(mas_bajo[v], mas_bajo[w])

    if orden[v] == mas_bajo[v]:

        nueva_cfc = []
        while True: 
            w = pila.desapilar()
            apilados.remove(w)
            nueva_cfc.append(w)
            if w == v:
                break
        cfcs.append(nueva_cfc)



def tarjan_puntos_articulacion(grafo, v, visitados, padre, orden, mas_bajo, ptos, es_raiz):
    hijos = 0
    mas_bajo[v] = orden[v]
    for w in grafo.adyacentes(v):
        if w not in visitados:
            hijos += 1
            orden[w] = orden[v] + 1
            padre[w] = v 
            visitados.add(w)
            tarjan_puntos_articulacion(grafo,w,visitados,padre,orden,mas_bajo,ptos,False)

            if mas_bajo[w] >= orden[v] and not es_raiz:
                ptos.add(v)

            mas_bajo[v] = min(mas_bajo[v],mas_bajo[w])

            
        elif padre[v] != w:
            mas_bajo[v] = min(mas_bajo[v], orden[w])

    if es_raiz and hijos > 1:
        ptos.add(v)