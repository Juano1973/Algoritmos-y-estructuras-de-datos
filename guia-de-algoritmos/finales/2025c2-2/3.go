package main

import (
	TDAheap "entrenamiento/tdas/cola_prioridad"
	"fmt"
)

func maximo(a, b int) int {
	return a - b
}

func desordenamientos(arr []int) []int {

	h := TDAheap.CrearHeapArr(arr, maximo)
	res := make([]int, 0)
	var aux int
	for i := 0; i < len(arr); i++ {

		if h.EstaVacia() {
			break
		}
		actual := h.Desencolar()
		if actual == arr[i] {
			if !h.EstaVacia() {
				aux = actual
				actual = h.Desencolar()
				h.Encolar(aux)
			}

			if i == len(arr)-1 {
				arr[len(arr)-1], arr[len(arr)-2] = arr[len(arr)-2], arr[len(arr)-1]
			}

		}

		res = append(res, actual)
	}

	return res
}

func main() {

	arr1 := []int{5, 4, 3, 2, 1}
	arr2 := []int{1, 2, 3, 4, 5, 6}
	arr3 := []int{92, 3, 52, 13, 2, 31, 1}

	fmt.Println(desordenamientos(arr1))
	fmt.Println(desordenamientos(arr2))
	fmt.Println(desordenamientos(arr3))

}
