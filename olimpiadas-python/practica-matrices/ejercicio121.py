# Ejercicio 121: Puntos de silla
# Lee n (1-10) y una matriz n×n de números 0-99 y muestra cada casilla que es la menor de su fila
# y la mayor de su columna (fila y columna desde 1); si no hay, NINGUNO. Si la entrada está mal, ERROR.
# Ejemplo: 3 / 5 7 9 / 1 2 3 / 4 6 8 → 1 1
# Tiempo: 58 minutos

import sys
linea = sys.stdin.read().split("\n")
if len(linea[0]) > 0  and linea[0].isdigit() and linea[0].isascii() and 1 <= int(linea[0]) <= 10 and len(linea) >= int(linea[0])+1:
	n = int(linea[0])
	matriz = []
	for i in range(1,n+1):
		linea[i] = linea[i].rstrip()
		lista = []
		trozos = linea[i].split()
		if len(trozos) != n:
			print("ERROR")
			sys.exit()
		
		for e in trozos:
			if not(e.isdigit() and e.isascii()):
				print("ERROR")
				sys.exit()
			e = int(e)
			if not(0 <= e <= 99):
				print("ERROR")
				sys.exit()
			lista.append(e)
		matriz.append(lista)
	resultado = []
	for  f in range(n):
		for c in range(n):
			valor = matriz[f][c]
			if valor == min(matriz[f]) and all(valor >= matriz[p][c] for p in range(n)):
				resultado.append(f+1)
				resultado.append(c+1)
				print(f+1, c+1)
	if len(resultado) == 0:
		print("NINGUNO")				

else:
	print("ERROR")
