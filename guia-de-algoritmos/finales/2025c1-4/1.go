package main

func countigSort(arr []int, k int, f func(int) int) []int {

	frecuencias := make([]int, k)
	for _, e := range arr {
		frecuencias[f(e)] += 1
	}

	inicios := make([]int, k)

	for i := 1; i < k; i++ {
		inicios[i] = inicios[i-1] + frecuencias[i-1]
	}

	res := make([]int, len(arr))

	for j := 0; j < len(arr); j++ {
		elem := arr[j]
		funcElem := f(elem)
		pos := inicios[funcElem]
		inicios[funcElem]++
		res[pos] = elem
	}

	return res
}

//La complejidad de esto tiende a O(n) ya que k es muy chico

func evaluar(k int) int {
	return -k
}
