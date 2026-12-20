# Ejercicio 142: Código postal de Las Palmas (calentamiento, repaso de la ficha 2)
# Varias líneas. Muestra VALIDO si la línea tiene exactamente 5 cifras del 0 al 9
# y empieza por 35; si no, ERROR.
# Ejemplo: 35001 → VALIDO | 38001 → ERROR | 3500 → ERROR | 35a01 → ERROR
# Tiempo: 11 minutos (con una pista)

import sys
palabra = "1234567890" 
for linea in sys.stdin:
	linea = linea.rstrip()

	if len(linea) != 5 or linea[0] != "3" or linea[1] != "5" or any(p not in palabra for p in linea):
		print("ERROR")
	else:
		print("VALIDO")
