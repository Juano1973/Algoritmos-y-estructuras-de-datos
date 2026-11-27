package main

import "fmt"

type personas struct {
	edad         int
	nombre       string
	nacionalidad int
}

func conuntsort(arr []personas, rango int, f func(personas) int) []personas {

	frecuencias := make([]int, rango)
	for _, p := range arr {
		frecuencias[f(p)] += 1
	}

	inicios := make([]int, 0)
	for i := 1; i < rango; i++ {
		inicios[i] = frecuencias[i-1] + inicios[i-1]
	}

	ordenado := make([]personas, len(arr))

	for i := 0; i < len(arr); i++ {
		elem := arr[i]
		funcElem := f(elem)
		pos := inicios[funcElem]
		inicios[funcElem] += 1
		ordenado[pos] = elem

	}

	return ordenado
}

func ninos(p personas) int {

	if p.edad > 12 {
		return 13
	}
	return p.edad
}

func adultos(p personas) int {
	if p.edad > 12 {
		return p.edad - 12 //Asi el adulto mas chico cae en 1, ya que hay 88 valores posibles
	}
	return 0
}

func edad(p personas) int {
	return p.edad
}

func nacionalidad(p personas) int {
	return p.nacionalidad
}

func main() {

	persona1 := personas{edad: 10, nacionalidad: 2}
	persona2 := personas{edad: 31, nacionalidad: 1}
	persona3 := personas{edad: 23, nacionalidad: 6}
	persona4 := personas{edad: 11, nacionalidad: 4}
	persona5 := personas{edad: 45, nacionalidad: 3}
	arr := []personas{persona1, persona2, persona3, persona4, persona5}

	ordenado1 := conuntsort(arr, 89, adultos)
	ordenado2 := conuntsort(ordenado1, 32, nacionalidad)
	fmt.Println(conuntsort(ordenado2, 14, edad)) //[0,12] U [13] -> todos los adultos

}
