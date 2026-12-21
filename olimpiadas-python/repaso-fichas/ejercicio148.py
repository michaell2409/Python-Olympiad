# Ejercicio 148: Buscaminas (repaso de la ficha 10: recorrer matrices, vecinos)
# Primera línea: n (filas) y m (columnas); después n líneas de m caracteres:
# "*" es una mina y "." una casilla vacía. Sustituye cada "." por el número de
# minas que tiene en sus 8 vecinas, sin salirse de la matriz.
# Ejemplo: 3 4 / *... / ..*. / .... → *211 / 12*1 / 0111
# Tiempo: 42 minutos (con pistas)

import sys
linea = sys.stdin.read().splitlines()
trozos = linea[0].split()
filas = int(trozos[0])
columnas = int(trozos[1])
matriz = []
respuesta = [["" for i in range(columnas)]for e in range(filas)]
for i in range(filas):
	matriz.append(list(linea[i+1]))
for i in range(filas):
	for e in range(columnas):
		contador = 0
		if matriz[i][e] == "*":
			respuesta[i][e] = "*"
		else:
			if e-1 >= 0 and matriz[i][e-1] == "*":
				contador = contador + 1
			if e+1 < columnas and matriz[i][e+1] == "*":
				contador = contador + 1
			if i+1 < filas and matriz[i+1][e] == "*":
				contador = contador + 1
			if i-1 >= 0 and matriz[i-1][e] == "*":
				contador = contador + 1
			if i+1 < filas and e+1 < columnas and matriz[i+1][e+1] == "*":
				contador = contador + 1
			if i-1 >= 0 and e-1 >= 0 and matriz[i-1][e-1] == "*":
				contador = contador + 1
			if i+1 < filas and e-1 >= 0 and  matriz[i+1][e-1] == "*":
				contador = contador + 1
			if i-1 >= 0 and e+1 < columnas and   matriz[i-1][e+1] == "*":
				contador = contador + 1	
			respuesta[i][e] = str(contador)						 
for fila in respuesta:
	print(*fila, sep="")
