package main

type hash[K comparable, V any] struct {
	tabla    []celdaHash[K, V]
	cantidad int
	tam      int
	borrados int
}

type celdaHash[K comparable, V any] struct {
	clave  K
	dato   V
	estado string
}

func (h *hash[K, V]) filtro(f func(V) bool) {

	for i, e := range h.tabla {

		if e.estado == "BORRADO" || e.estado == "VACIO" {
			continue
		}

		if !f(e.dato) {
			h.tabla[i].estado = "BORRADO"
			h.cantidad--
			h.borrados++
		}
	}
}
