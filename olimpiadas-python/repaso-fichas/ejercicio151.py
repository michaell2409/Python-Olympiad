# Ejercicio 151: La espiral (repaso de la ficha 11: espiral, serpiente y giro)
# Una línea con n (filas) y m (columnas). Rellena una matriz n x m con los números
# del 1 al n·m en espiral (sentido de las agujas del reloj, empezando arriba a la
# izquierda). Método del robot: sigue recto y gira a la derecha si la siguiente
# casilla está fuera o ya ocupada.
# Ejemplo: 3 4 → 1 2 3 4 / 10 11 12 5 / 9 8 7 6
# Tiempo: 10 minutos escribiéndolo de memoria (antes, 1 h 28 min entendiendo la espiral)

entrada = list(map(int, input().split()))
filas = entrada[0]
columnas = entrada[1]
matriz = [[0 for f in range(columnas) ]for e in range(filas)] 

direcionesdefilas = [0,1,0,-1]
direcionesdecolumnas = [1,0,-1,0]

f = 0
c = 0
d = 0

for i in range(1, columnas * filas + 1):
	matriz[f][c] = i
	df = f + direcionesdefilas[d]
	dc = c + direcionesdecolumnas[d]
	if not ( 0 <= df < filas and 0 <= dc < columnas) or matriz[df][dc] != 0:
		d = ( d + 1 ) % 4
		df = f + direcionesdefilas[d]
		dc = c + direcionesdecolumnas[d]
	f = df
	c = dc

for i in matriz:
	print(*i)
