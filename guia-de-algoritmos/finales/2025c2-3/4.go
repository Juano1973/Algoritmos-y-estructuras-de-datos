package main

type Arbol[T any] struct {
	izq  *Arbol[T]
	der  *Arbol[T]
	dato T
}

/*

	10
  /    \
5		11
	   /
	  8

*/

func (ab *Arbol[T]) esABBInOrder(anterior **T, comparacion func(T, T) int) bool {

	if ab == nil {
		return true
	}

	if ab.izq != nil {
		if !ab.izq.esABBInOrder(anterior, comparacion) {
			return false
		}
	}

	if *anterior != nil && comparacion(**anterior, ab.dato) >= 0 {
		return false
	}

	*anterior = &ab.dato

	if ab.der != nil {
		if !ab.der.esABBInOrder(anterior, comparacion) {
			return false
		}
	}

	return true
}

func (ab *Arbol[T]) esABB(comparacion func(T, T) int) bool {

	var anterior *T = nil
	return ab.esABBInOrder(&anterior, comparacion)
}
