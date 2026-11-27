package main

import l "entrenamiento/tdas/lista"

type abb[K comparable, V any] struct {
	raiz     *nodoAbb[K, V]
	comparar func(K, K) int
	cantidad int
}

type nodoAbb[K comparable, V any] struct {
	izq   *nodoAbb[K, V]
	der   *nodoAbb[K, V]
	clave K
	dato  V
}

func (abb *abb[K, V]) Interseccion(otro *abb[K, V]) l.Lista[K] {

	lis := l.CrearListaEnlazada[K]()

	iterador(abb.raiz, otro.raiz, &lis, abb.comparar)

	return lis
}

func iterador[K comparable, V any](a, b *nodoAbb[K, V], li *l.Lista[K], cmp func(K, K) int) {

	if a == nil || b == nil {
		return
	}

	iterador(a.izq, b.izq, li, cmp)

	if cmp(a.clave, b.clave) == 0 {
		(*li).InsertarUltimo(a.clave)
	}

	iterador(a.der, b.der, li, cmp)

}
