# Ejercicio 118: Filas sin repetidos
# Lee n (1-10) y una matriz n×n de números 0-99 y muestra las filas (contando desde 1) que tienen
# todos sus números distintos; si no hay ninguna, NINGUNA. Si la entrada está mal, ERROR.
# Ejemplo: 3 / 1 2 3 / 4 4 5 / 7 8 9 → 1 3 | 2 / 1 1 / 2 2 → NINGUNA
# Tiempo: 1 hora y 24 minutos (la validación me salió de memoria; me costó el interruptor por fila)

import sys
linea = sys.stdin.read().split("\n")
if   linea[0].isdigit() and linea[0].isascii() and 1 <= int(linea[0]) <= 10 and len(linea) >= int(linea[0]) + 1 :
	contador = 0
	n = int(linea[0])
	matriz = []
	for i in range(1, n+1):
		lista = []
		q = linea[i].split() 
		if len(q) != n:
			print("ERROR")
			sys.exit()
		for e in q:
			if not (e.isdigit() and e.isascii()):
				print("ERROR")
				sys.exit()
			e = int(e)
			if not (0 <= e <= 99):
				print("ERROR")
				sys.exit()
			lista.append(e)
		matriz.append(lista)

	 
	resultado = []
	for fila in matriz:
		norepetidos = True
		contador = contador + 1 
		for x in fila:
			if fila.count(x) > 1:
				norepetidos = False
		
		if 	norepetidos:
			resultado.append(contador)


	if len(resultado) == 0:
		print("NINGUNA")
	else:
		print(*resultado)			
	
		 			


				



else:
	print("ERROR")
