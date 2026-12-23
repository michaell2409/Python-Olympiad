# Ejercicio 156: Códigos sin letras repetidas seguidas (repaso de la ficha 13: recursión)
# Lee n (1 <= n <= 8) y muestra, en orden alfabético, todos los códigos de n letras
# formados con A, B y C en los que no haya dos letras iguales seguidas.
# Ejemplo: 2 → AB / AC / BA / BC / CA / CB
# Tiempo: 25 minutos (con pistas)

entrada = int(input())
 
def generar(texto):
	if len(texto) == entrada:
		
		print(texto)
		
	else:
		if texto == "" or texto[-1] != "A": 
			generar(texto + "A")	 
		if texto == "" or texto[-1] != "B":
			generar(texto + "B")
		if texto == "" or texto[-1] != "C":
			generar(texto + "C")
generar("")
