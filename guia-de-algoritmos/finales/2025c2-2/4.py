from grafo import Grafo




def es_conexo(grafo: Grafo):


    visitados = set()
    origen = grafo.vertice_aleatorio()
    visitados.add(origen)
    dfs(grafo, origen,visitados)
    for v in grafo.obtener_vertices():
        if v not in visitados:
            return False

    return True


def dfs(grafo:Grafo, v, visitados):
    
    for w in grafo.adyacentes(v):
        if w not in visitados:
            visitados.add(w)
            dfs(grafo,w,visitados)
            