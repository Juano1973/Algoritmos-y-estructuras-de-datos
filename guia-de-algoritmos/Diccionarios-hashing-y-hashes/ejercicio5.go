package main

import TDAhash "entrenamiento/tdas/diccionario"

func mas_de_la_mitad(arr []int) bool {

	hash := TDAhash.CrearHash[int, int]()

	for _, elemn := range arr {
		if !hash.Pertenece((elemn)) {
			hash.Guardar(elemn, 1)
		}

		cant := hash.Obtener(elemn)
		hash.Guardar(elemn, cant+1)
	}

	var encontrado bool = false
	largo := len(arr)
	hash.Iterar(func(clave, dato int) bool {

		if dato == largo/2 {
			encontrado = true
		}

		return true
	})

	return encontrado
}
