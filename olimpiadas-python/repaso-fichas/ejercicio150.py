# Ejercicio 150: La serpiente (repaso de la ficha 11: espiral, serpiente y giro)
# Una línea con n (filas) y m (columnas). Rellena una matriz n x m con los números
# del 1 al n·m en forma de serpiente: las filas impares de izquierda a derecha y
# las pares de derecha a izquierda.
# Ejemplo: 3 4 → 1 2 3 4 / 8 7 6 5 / 9 10 11 12
# Tiempo: 19 minutos (la relleno normal y le doy la vuelta a una fila de cada dos)

import sys
linea = sys.stdin.read().splitlines()
trozos = linea[0].split()
filas = int(trozos[0])
columnas = int(trozos[1])
matriz = []
contador = 1 
for i in range(filas):
	q = []
	for e in range(columnas):
		q.append(contador)
		contador = contador + 1
	matriz.append(q)
for i in range(1,len(matriz),2):
	matriz[i] =  matriz[i][::-1]
for i in matriz:
	print(*i)
