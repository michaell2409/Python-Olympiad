# Ejercicio 153: Muchas matrices (repaso de la ficha 12: varios casos seguidos)
# Varias matrices seguidas: cada una empieza con "n m" y sigue con n filas de m
# enteros; la entrada termina con "0 0". Para cada matriz muestra
# "Caso K: SUMA MAYOR". Se recorre con un puntero pos.
# Ejemplo: 2 3 / 1 2 3 / 4 5 6 / 1 1 / -7 / 0 0 → Caso 1: 21 6 / Caso 2: -7 -7
# Tiempo: 47 minutos (con pistas)

import sys
linea = sys.stdin.read().splitlines()

pos = 0
contador = 1

while linea[pos] != "0 0": 
	
	matriz = []
	numeroparaprobar = -9999999999999
	resultado1 = 0
	 
		
	trozos = linea[0 + pos ].split()
	fila = int(trozos[0])
	columna = int(trozos[1])

	for i in range(fila):
		q = []
		m = linea[i+1+pos].split()
		for e in m:
			q.append(int(e))
		matriz.append(q)	 


	for i in range(fila):
		for e in range(columna):
			resultado1 = resultado1 + matriz[i][e]
			if matriz[i][e] > numeroparaprobar:
				numeroparaprobar = matriz[i][e]
	
	print(f"Caso {contador}: {resultado1} {numeroparaprobar}")
	contador = contador + 1
	

	pos = pos + fila + 1
