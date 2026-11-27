package main

type listaEnlazada[T any] struct {
	primero  *nodo[T]
	ultimo   *nodo[T]
	cantidad int
}

type nodo[T any] struct {
	dato      T
	siguiente *nodo[T]
}

func (l *listaEnlazada[T]) Downsample(k int) {
	if k <= 0 || l.primero == nil {
		return
	}

	var anterior *nodo[T]
	actual := l.primero
	pos := 1

	for actual != nil {
		if pos%k == 0 {
			siguiente := actual.siguiente
			if anterior == nil {
				l.primero = siguiente
			} else {
				anterior.siguiente = siguiente
			}
			actual = siguiente
		} else {
			anterior = actual
			actual = actual.siguiente
		}
		pos++
	}
}
