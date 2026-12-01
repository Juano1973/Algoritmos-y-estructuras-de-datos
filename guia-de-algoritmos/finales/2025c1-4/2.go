package main

import hash "entrenamiento/tdas/diccionario"

func mas_de_la_mitad(arr []int) bool {

	h := hash.CrearHash[int, int]()

	for _, e := range arr {
		if !h.Pertenece(e) {
			h.Guardar(e, 0)
		}

		cant := h.Obtener(e)
		h.Guardar(e, cant+1)
	}

	encontrado := false
	largo := len(arr)

	h.Iterar(func(clave int, valor int) bool {

		if valor > largo/2 {
			encontrado = true
		}

		return true
	})

	return encontrado

}
