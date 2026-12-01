



class Grafo:
    ...

class Heap:
    ...

def dijkstra_modificado(grafo, origen):

    padre = {}
    primer_vertice = {origen: None}
    dist = {v: float("inf") for v in grafo.obtener_vertices()}
    dist[origen] = 0


    h = Heap()

    h.encolar((0,origen))

    while not h.estavacio():

        _,v = h.desencolar()
        for w in grafo.adyacentes(v):

            distancia_por_aca = dist[v] + grafo.peso_arista(v,w)
            if v == origen:
                cand_primero = w
            else:
                cand_primero = primer_vertice[v]

            if distancia_por_aca < dist[w]:
                dist[w] = distancia_por_aca
                padre[w] = v
                primer_vertice[w] = cand_primero
                h.encolar((distancia_por_aca, w))

            elif distancia_por_aca == dist[w]:
                actual_primero = primer_vertice[w]
                if actual_primero is not None and cand_primero is not None:
                    if dist[cand_primero] < dist[actual_primero]:
                        padre[w] = v
                        primer_vertice[w] = cand_primero


    return padre, dist, primer_vertice