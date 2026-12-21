# Ejercicio 152: Girar la matriz 90° (repaso de la ficha 11: espiral, serpiente y giro)
# Primera línea: n (filas) y m (columnas); después n líneas con m enteros.
# Muestra la matriz girada 90° a la derecha (m filas y n columnas).
# Ejemplo: 2 3 / 1 2 3 / 4 5 6 → 4 1 / 5 2 / 6 3
# Tiempo: 23 minutos (traspuesta y luego cada fila al revés)

import sys
linea = sys.stdin.read().splitlines()
trozos = linea[0].split()
fila = int(trozos[0])
columna = int(trozos[1])
matriz = []
resultadoahorasiquesi = []
for i in range(fila):
	matriz.append(linea[i+1].split())

resultado = [[""for i in range(fila) ]for e in range(columna)]
for i in range(columna):
	for c in range(fila):
		resultado[i][c] = matriz[c][i]
for i in resultado:
	resultadoahorasiquesi.append(i[::-1])
for i in resultadoahorasiquesi:
	print(*i)
