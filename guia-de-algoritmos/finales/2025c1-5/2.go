package main

import "fmt"

func esta_ordenado(arr []int) bool {

	if len(arr) <= 1 {
		return true
	}

	return _esta_ordenado(0, len(arr)-1, arr)
}

func _esta_ordenado(ini, fin int, arr []int) bool {

	if ini >= fin {
		return true
	}

	medio := (ini + fin) / 2

	if arr[medio] > arr[medio+1] {
		return false
	}

	izq := _esta_ordenado(ini, medio, arr)
	der := _esta_ordenado(medio+1, fin, arr)

	return izq && der

}

func main() {

	arr := make([]int, 0)
	for i := range 100000 {
		if i == 8765 {
			arr = append(arr, 7)
			continue
		}
		arr = append(arr, i)
	}

	fmt.Println(esta_ordenado(arr))
}
