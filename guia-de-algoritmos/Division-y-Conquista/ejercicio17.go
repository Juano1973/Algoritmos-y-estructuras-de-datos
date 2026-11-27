package main

/*
Puedo partir el arreglo a la mitad, ya que se que es un cantandidad par,
puedo usar una llamada para cada mitad
*/

// CASO {A,B,1,2}
//
//{A,B} {1,2}
//{A} {B} {1} {2}
//
//{A,1} {B,2}

// CASO {A,B,C,D,1,2,3,4}
// {A,B} {C,D} {1,2} {3,4}

//NO SE ME OCURRE COMO RESOLVER ESTO, ES LO MAS JODIDO QUE VI EN MI VIDA,
//SI ESTAS LEYENDO ESTO, QUE LA FIUBA SE APIADE DE TU ALMA

func ordenar_arreglo(arr []int) []int {
	return _ordenar_arreglo(arr, 0, len(arr))
}

func _ordenar_arreglo(arr []int, ini, fin int) []int {

	if ini >= fin {
		return arr
	}

	return []int{1, 2, 3, 4}
}
