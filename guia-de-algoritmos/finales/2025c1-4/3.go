package main

func todoOkElDía(n int) bool

func buscarDiaFalla(diasTotales int) int {
	return _buscarDiaFalla(0, diasTotales)
}

func _buscarDiaFalla(ini, fin int) int {

	if ini >= fin {
		return ini
	}

	medio := (ini + fin) / 2
	if todoOkElDía(medio) {
		return _buscarDiaFalla(medio+1, fin)
	}

	return _buscarDiaFalla(ini, medio)

}

//Log_2(1) = 0 < 1  -> O(n^1)
