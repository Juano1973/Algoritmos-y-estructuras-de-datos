package main

type arbol struct {
	izq  *arbol
	der  *arbol
	dato int
}

func (a *arbol) _cumple_heap() bool {

	var izq bool = true
	var der bool = true

	if a.izq != nil {
		izq = a.izq._cumple_heap()
	}

	if (a.izq != nil && a.izq.dato >= a.dato) || (a.der != nil && a.der.dato >= a.dato) {
		return false
	}

	if a.der != nil {
		der = a.der._cumple_heap()
	}

	return izq && der

}
