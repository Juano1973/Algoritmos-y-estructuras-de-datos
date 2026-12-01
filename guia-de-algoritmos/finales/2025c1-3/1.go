package main

type heap[T any] struct {
	comparacion func(T, T) int
	arreglo     []T
	cant        int
}

func (h *heap[T]) Invertir() {

	//cmp_actual := h.comparacion

}
