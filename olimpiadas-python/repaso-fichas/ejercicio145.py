# Ejercicio 145: Matriz traspuesta (repaso de la ficha 9: matrices, crear y leer)
# Primera línea: n (filas) y m (columnas); después n líneas con m enteros.
# Muestra la traspuesta (m filas y n columnas): las filas pasan a ser columnas.
# Ejemplo: 2 3 / 1 2 3 / 4 5 6 → 1 4 / 2 5 / 3 6
# Tiempo: 1 hora y 8 minutos (con pistas)

import sys
linea = sys.stdin.read().splitlines()
trozos = linea[0].split()
filas = int(trozos[0])
columnas = int(trozos[1])
matriz = [["" for c in range(filas)]for f in range(columnas)]
matriz1 = []
for i in range(filas):
	w = []
	m = linea[i+1].split()
	for e in m:
		w.append(int(e))
	matriz1.append(w)	
for i in range(columnas):
	for e in range(filas):
		matriz[i][e] = matriz1[e][i]
for i in matriz:
	print(*i)
