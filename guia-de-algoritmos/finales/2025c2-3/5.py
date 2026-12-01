from grafo import Grafo


#Se me ocurre, verificar que sea conexo y contar si las aristas me dan V-1, 

def es_conexo(grafo: Grafo):

    vertices = grafo.obtener_vertices()
    if len(vertices) == 0:
        return True

    visitados = set()
    dfs(grafo,grafo.vertice_aleatorio(),visitados)
    return len(visitados) == len(grafo.obtener_vertices())


def contar_aristas(grafo: Grafo):
    aristas = 0
    for v in grafo.obtener_vertices():
        for w in grafo.adyacentes(v):    
                aristas += 1
    return aristas // 2

def es_unico_camino(grafo: Grafo):

    if len(grafo) == 0:
        return True
    
    return es_conexo(grafo) and contar_aristas(grafo) == (len(grafo.obtener_vertices()) - 1)

