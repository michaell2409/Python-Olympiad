# Ejercicio 143: Contar palabras (repaso de la ficha 8: diccionarios)
# Varias líneas de texto. Cuenta cuántas veces aparece cada palabra sin distinguir
# mayúsculas de minúsculas y muestra "palabra cantidad" ordenado alfabéticamente.
# Ejemplo: el perro y el gato / El gato duerme → duerme 1, el 3, gato 2, perro 1, y 1
# Tiempo: 19 minutos (con pistas)

import sys
dicionario = {}
for linea in sys.stdin:
	
	linea = linea.lower()
	trozos = linea.split()
	for i in trozos:
		if i in dicionario:
			dicionario[i] = dicionario[i] + 1
		else:
			dicionario[i] = 1

for i in sorted(dicionario):
	print(i, dicionario[i])
