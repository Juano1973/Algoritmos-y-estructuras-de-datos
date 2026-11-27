from grafo import Grafo
from algoritmos_grafo import obtener_aristas, UnionFind

class Heap:
    ...

def dijkstra(grafo: Grafo, origen):

    h = Heap()
    dist = {v: float("inf") for v in grafo.obtener_vertices()}
    padre = {origen: None}
    dist[origen] = 0

    h.Encolar((0,origen))

    while not h.EstaVacio():
        v = h.Desencolar()

        for w in grafo.adyacentes(v):
            distancia_por_aca = dist[v] + grafo.peso_arista(v,w)
            if distancia_por_aca < dist[w]:
                padre[w] = v
                dist[w] = distancia_por_aca
                Heap.Encolar((distancia_por_aca,w))


    return padre, dist



def bellman_ford(grafo,origen):

    aristas = obtener_aristas(grafo)
    dist = {v: float("inf") for v in grafo.obtener_vertices()}
    padre = {origen: None}
    dist[origen] = 0
    for i in range(len(grafo.obtener_vertices())):
        cambio = False

        for origen, desinto, peso in aristas:
            distancia_por_aca = dist[origen] + peso
            if distancia_por_aca < dist[desinto]:
                dist[desinto] = distancia_por_aca
                padre[desinto] = origen
                cambio = True
        if not cambio:
            return padre, dist

    for v,w, peso in aristas:
        distancia_por_aca = dist[v] + peso
        if distancia_por_aca < dist[w]:
            return None

    return padre, dist


def prim(grafo: Grafo):
    origen = grafo.vertice_aleatorio()
    h = Heap()
    nuevo_grafo = Grafo(es_dirigido=False, vertices_iniciales= grafo.obtener_vertices())
    visitados = set()
    visitados.add(origen)
    for w in grafo.adyacentes(origen):
        h.Encolar((grafo.peso_arista(origen,w),origen,w))
        

    while not h.EstaVacio():

        v,w,peso = h.Desencolar()

        if w in visitados:
            continue

        nuevo_grafo.agregar_arista(v,w,peso)
        visitados.add(w)

        for x in grafo.adyacentes(w):
            if x in visitados:
                continue
            h.Encolar((grafo.peso_arista(w,x),w,x))
            

    return nuevo_grafo


def kruskal(grafo):
    ar = obtener_aristas(grafo)
    aristas = sorted(ar)
    conjuntos = UnionFind(grafo.obtener_vertices())
    nuevo_grafo = Grafo(False,grafo.obtener_vertices())
    for v,w,peso in aristas:

        if conjuntos.find(v) == conjuntos.find(w):
            continue

        nuevo_grafo.agregar_arista(v,w,peso)

        conjuntos.union(v,w)

    return nuevo_grafo



def tarjan_puntos_articulacion(grafo, v, visitados, padre, orden, mas_bajo, ptos, es_raiz):
    hijos = 0
    mas_bajo[v] = orden[v]
    for w in grafo.adyacentes(v):
        if w not in visitados:
            hijos += 1
            orden[w] = orden[v] + 1
            padre[w] = v
            visitados.add(w)
            tarjan_puntos_articulacion(grafo, w, visitados, padre, orden, mas_bajo, ptos, es_raiz=False)

            # Lo siguiente se ejecuta una vez ya aplicado a W, y recursivamente a sus hijos
            if mas_bajo[w] >= orden[v] and not es_raiz:
                # No hubo forma de pasar por arriba a este vertice, es punto de articulacion
                # se podría agregar como condicion "and v not in ptos" (ya que podria darse por mas de una rama)
                ptos.add(v)
            # Al volver me quedo con que puedo ir tan arriba como mi hijo, si es que me supera
            mas_bajo[v] = min(mas_bajo[v], mas_bajo[w])
        elif padre[v] != w: # evitamos considerar a la arista con el padre como una de retorno
            # Si es uno ya visitado, significa que puedo subir (si es que no podia ya ir mas arriba)
            mas_bajo[v] = min(mas_bajo[v], orden[w])

    if es_raiz and hijos > 1:
        ptos.add(v)


def puntos_articulacion(grafo):
    origen = grafo.random()
    origen = "A"
    puntos_articulacion = set()
    tarjan_puntos_articulacion(grafo, origen, {origen}, {origen: None}, {origen: 0}, {}, puntos_articulacion, True)
    return puntos_articulacion


def tarjan_cfc(grafo, v, visitados, orden, mas_bajo, pila, apilados, cfcs, contador_global):
    orden[v] = mas_bajo[v] = contador_global[0]
    contador_global[0] += 1
    visitados.add(v)
    pila.apilar(v)
    apilados.add(v)
    for w in grafo.adyacentes(v):
        if w not in visitados:
            # llamamos recursivamente
            tarjan_cfc(grafo, w, visitados, orden, mas_bajo, pila, apilados, cfcs, contador_global)
        if w in apilados:
            # Nos tenemos que fijar que este entre los apilados y que no estemos viendo a un vertice visitado
            # en otro dfs hecho antes --> no son parte de la misma CFC porque habrian sido visitados en el mismo DFS
            mas_bajo[v] = min(mas_bajo[v], mas_bajo[w])

    if orden[v] == mas_bajo[v]:
        # Se cumple condicion de cierre de CFC, armamos
        nueva_cfc = []
        while True: # porque python no tiene un do-while
            w = pila.desapilar()
            apilados.remove(w)
            nueva_cfc.append(w)
            if w == v:
                break
        cfcs.append(nueva_cfc)

class Pila():
    ...

def cfcs_grafo(grafo):
    resultados = []
    visitados = set()
    for v in grafo:
        if v not in visitados:
            tarjan_cfc(grafo, v, visitados, {}, {}, Pila(), set(), resultados, [0])
    return resultados