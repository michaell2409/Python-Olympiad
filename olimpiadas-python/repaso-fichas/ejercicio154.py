# Ejercicio 154: El número más repetido (repaso de la ficha 12: varios casos seguidos)
# Primera línea: T casos. Cada caso: una línea con n y otra con n enteros.
# Para cada caso muestra "Caso #K: X", siendo X el número que más se repite
# (si hay empate, el más pequeño).
# Ejemplo: 3 / 5 / 1 2 2 3 3 / 1 / 7 / 6 / 4 4 -1 -1 -1 4 → Caso #1: 2 / Caso #2: 7 / Caso #3: -1
# Tiempo: 1 hora y 11 minutos (con pistas; saqué la cantidad máxima sin .values())

import sys
linea = sys.stdin.read().splitlines()
contador = 1
pos = 0
while pos != int(linea[0]) * 2:
	trozos = linea[2 + pos].split()
	dicionario = {}
	o = []
	u = []

	lista = [int(i) for i in trozos]

	for i in lista:
		if i in dicionario:
			dicionario[i] = dicionario[i] + 1
		else:
			dicionario[i] = 1
	

	for i in dicionario:
		u.append(dicionario[i])
	m = max(u) 
	for i in dicionario:
		if dicionario[i] == m:
			o.append(i)
	

		 		
		
		
	print(f"Caso #{contador}: {min(o)}")		
	contador = contador + 1
	pos = pos + 2
