package main

import TDAheap "entrenamiento/tdas/cola_prioridad"

func cmp(a, b int) int {
	return a - b
}

func maxima_suma(k int, arr []int) []int {
	res := make([]int, 0)

	heap := TDAheap.CrearHeap(cmp)
	for _, e := range arr {
		heap.Encolar(e)
	}

	for range k {
		res = append(res, heap.Desencolar())
	}

	return res

}
