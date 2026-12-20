# Ejercicio 146: Suma por columnas (repaso de la ficha 9: matrices, crear y leer)
# Primera línea: n (filas) y m (columnas); después n líneas con m enteros.
# Muestra la suma de cada columna y el número (desde 1) de la columna con la suma
# más alta; si hay empate, la de número más pequeño.
# Ejemplo: 3 4 / 1 2 3 4 / 5 6 7 8 / -1 0 2 1 → 5 8 12 13 / 4
# Tiempo: 28 minutos

import sys
linea = sys.stdin.read().splitlines()
matriz = []
trozos = linea[0].split()
filas = int(trozos[0])
columnas = int(trozos[1])
respuesta = []
for i in range(int(trozos[0])):
	w = []
	m = linea[i+1].split()
	for e in m:
		w.append(int(e))
	matriz.append(w)
for i in range(columnas):
	q = 0
	for e in range(filas):
		q = q + matriz[e][i]
	respuesta.append(q)
print(*respuesta)
print(respuesta.index(max(respuesta))+1)
