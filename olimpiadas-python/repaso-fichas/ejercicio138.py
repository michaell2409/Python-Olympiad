# Ejercicio 138: Posiciones en el alfabeto (repaso de la ficha 6: textos y alfabetos)
# Varias líneas; cada una debería ser una palabra solo con minúsculas de la a a la z.
# Si es válida, muestra la posición de cada letra (a = 1 ... z = 26); si no, ERROR.
# Ejemplo: abc → 1 2 3 | hola → 8 15 12 1 | Hola → ERROR | (línea vacía) → ERROR
# Tiempo: 17 minutos (con pistas)

import sys
import string
for linea in sys.stdin:
	linea = linea.rstrip("\n")
	lista = []
	if len(linea) > 0 and all(p in string.ascii_lowercase for p in linea):
		for i in linea:
			lista.append(string.ascii_lowercase.index(i)+1)
		print(*lista)
	else:
		print("ERROR")
