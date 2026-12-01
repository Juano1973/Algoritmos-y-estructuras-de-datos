
from grafo import Grafo

class Heap:
    ...

def obtener_tiempo(x,y):
    ...

def camino_minimo(grafo: Grafo, origen):

    dist = {v: float("inf") for v in grafo.obtener_vertices()}
    dist[origen] = 0
    padre = {origen : None}
    h = Heap()

    h.Encolar((0,origen))

    while not h.EstaVacia():

        tiempo_actual ,v = h.Desencolar()
        for w in grafo.adyacentes(v):
            distancia_por_aca = obtener_tiempo(Grafo, v,w, tiempo_actual) 
            if distancia_por_aca < dist[w]:
                dist[w] = distancia_por_aca
                padre[w] = v
                h.Encolar((distancia_por_aca,w))

    return padre, origen