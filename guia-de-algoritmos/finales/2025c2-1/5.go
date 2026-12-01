package main

import "fmt"

func cuantas_veces(arr []int, num int) int {

	if len(arr) == 0 {
		return 0
	}

	izq := _cuantas_veces_izq(arr, 0, len(arr), num)
	der := _cuantas_veces_der(arr, 0, len(arr), num)

	return der - izq
}

func _cuantas_veces_izq(arr []int, ini, fin, num int) int {

	if ini >= fin {
		return ini
	}

	medio := (ini + fin) / 2

	if arr[medio] >= num {
		return _cuantas_veces_izq(arr, ini, medio, num)
	}

	return _cuantas_veces_izq(arr, medio+1, fin, num)

}

func _cuantas_veces_der(arr []int, ini, fin, num int) int {

	if ini >= fin {
		return ini
	}

	medio := (ini + fin) / 2

	if arr[medio] <= num {
		return _cuantas_veces_der(arr, medio+1, fin, num)

	}

	return _cuantas_veces_der(arr, ini, medio, num)

}

func main() {
	arr := []int{1, 2, 2, 2, 5, 8, 8}

	fmt.Println(cuantas_veces(arr, 2)) // Tiene que dar 3
	fmt.Println(cuantas_veces(arr, 8)) // Tiene que dar 2
	fmt.Println(cuantas_veces(arr, 1)) // Tiene que dar 1 (acá te va a dar 0)
	fmt.Println(cuantas_veces(arr, 4)) // Tiene que dar 0
}
