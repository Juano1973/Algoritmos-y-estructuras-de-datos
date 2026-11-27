from grafo import Grafo
from algos_graf import Heap, obtener_aristas, UnionFind


def dijkstra(grafo: Grafo, origen):

    dist = {v: float("inf") for v in grafo.obtener_vertices()}
    dist[origen] = 0

    padre = {origen: None}

    h = Heap()
    h.Encolar((0,origen))

    while not h.EstaVacio():

        _, v = h.Desencolar()
        for w in grafo.adyacentes(v):
            distancia_por_aca = dist[v] + grafo.peso_arista(v,w)
            if distancia_por_aca < dist[w]:
                dist[w] = distancia_por_aca
                padre[w] = v
                h.Encolar((distancia_por_aca,w))

    return padre, dist



def bellam_ford(grafo: Grafo, origen):

    dist = {v: float("inf") for v in grafo.obtener_vertices()}
    dist[origen] = 0

    padre = {origen: None}

    aristas = obtener_aristas(grafo)

    for i in range(len(grafo.obtener_vertices())):

        cambio = False

        for v,w,peso in aristas:
            distancia_por_aca = dist[v] + grafo.peso_arista(v,w)
            if distancia_por_aca < dist[w]:
                dist[w] = distancia_por_aca
                padre[w] = v
                cambio = True

        if not cambio:
            return padre, dist


    for x,y,p in aristas:
        distancia_por_aca = dist[x] + grafo.peso_arista(x,y)
        if distancia_por_aca < dist[y]:
            return None

    return padre, dist



def prim(grafo: Grafo):

    nuevo_grafo = Grafo(es_dirigido=False, vertices_iniciales=grafo.obtener_vertices())

    h = Heap()
    visitados = set()

    origen = grafo.vertice_aleatorio()
    visitados.add(origen)

    for w in grafo.adyacentes(origen):

        h.Encolar(((origen,w),grafo.peso_arista(origen,w)))

    while not h.EstaVacia():

        v,w,p = h.Desencolar()

        if w in visitados:
            continue

        nuevo_grafo.agregar_arista(v,w,p)

        visitados.add(w)


        for x in grafo.adyacentes(w):
            if x in visitados:
                continue

            h.Encolar((w,x),grafo.peso_arista(w,x))

    return nuevo_grafo



def Kruskal(grafo: Grafo):

    aristas = sorted(obtener_aristas(grafo))
    conjuntos = UnionFind(grafo.obtener_vertices())
    nuevo_grafo = Grafo(es_dirigido=False,vertices_iniciales=grafo.obtener_vertices())

    for a in aristas:

        v,w,p = a

        if conjuntos.find(v) == conjuntos.find(w):
            continue

        nuevo_grafo.agregar_arista(v,w,p)

        conjuntos.union(v,w)

    return nuevo_grafo



def tarjan_cfc(grafo, v, visitados, orden, mas_bajo, pila, apilados, cfcs, contador_global):

    #FASE DE GUARDADO
    mas_bajo[v] = orden[v] = contador_global[0]

    contador_global[0] += 1
    
    visitados.add(v)
    pila.apilar(v)
    apilados.add(v)

    #FASE DE RECORRIDO
    for w in grafo.adyacentes(v):

        if w not in visitados:
            tarjan_cfc(grafo,w,visitados,orden,mas_bajo,pila,apilados,cfcs,contador_global)

        if w in apilados:
            mas_bajo[v] = min(mas_bajo[v],mas_bajo[w])

    #FASE DE GUARDADO
    if orden[v] == mas_bajo[v]: #En este caso, v, es cuando rompe

        nueva_cfc = []
        while True:

            w = pila.Desapilar()
            apilados.remove(w)
            nueva_cfc.append(w)

            if w == v:
                break
        cfcs.append(nueva_cfc)



def tarjan_puntos_articulacion(grafo, v, visitados, padre, orden, mas_bajo, ptos, es_raiz):

    hijos = 0
    mas_bajo[v] = orden[v]

    #RECORRO ADYACENTES
    for w in grafo.adyacentes(v):
        if w not in visitados:

            #GUARDO Y HAGO DFS
            hijos += 1
            orden[w] = orden[v] + 1
            padre[w] = v
            visitados.add(w)
            tarjan_puntos_articulacion(grafo,w,visitados,padre,orden,mas_bajo,ptos,False)

    #DOBLE CHECK
            if mas_bajo[v] >= orden[v] and not es_raiz:
                ptos.add(v)

            mas_bajo[v] = min(mas_bajo[v],mas_bajo[w])

        elif padre[v] != w:
            mas_bajo[v] = min(mas_bajo[v],orden[w])

    #SI ES RAIZ LO AGREGO
    if es_raiz and hijos > 1:
        ptos.add(v)
