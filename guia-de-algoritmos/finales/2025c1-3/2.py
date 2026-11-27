



class Grafo:
    ...

class Heap:
    ...

def dijkstra_modificado(grafo, origen):

    padre = {}
    dist = {v: float("inf") for v in grafo.obtener_vertices()}
    dist[origen] = 0


    h = Heap()

    h.encolar((0,origen))

    while not h.estavacio():

        _,v = h.desencolar()
        for w in grafo.adyacentes(v):

            distancia_por_aca = dist[v] + grafo.peso_arista(v,w)
            if distancia_por_aca < dist[w]:
                dist[w] = distancia_por_aca
                padre[w] = v
                h.encolar((distancia_por_aca,w))


    return padre, dist