# Ejercicio 149: Cimas (repaso de la ficha 10: vecinos con lista de direcciones)
# Primera línea: n (filas) y m (columnas); después n líneas con m enteros.
# Una casilla es cima si es estrictamente mayor que todas sus vecinas existentes (hasta 8).
# Muestra cuántas cimas hay y la fila y columna (desde 1) de cada una, en orden de lectura.
# Ejemplo: 3 4 / 1 2 1 5 / 3 9 2 4 / 1 1 8 6 → 2 / 1 4 / 2 2
# Tiempo: 42 minutos (aprendí la lista de direcciones y a desempaquetar en el for)

import sys
linea = sys.stdin.read().splitlines()
trozos = linea[0].split()
filas = int(trozos[0])
columnas = int(trozos[1])
matriz = []
cimas = 0
posiciones = [] 
direciones = [[1,1],[0,1],[1,0],[0,-1],[-1,0],[-1,-1],[1,-1],[-1,1]] 
for i in range(filas):
	q = []
	for m in linea[i+1].split():
		q.append(int(m))
	matriz.append(q)
for f in range(filas):
	for c in range(columnas):
		es_cima = True
		for df, dc in direciones:
			ff = f + df
			fc = c + dc
			if 0 <= ff < filas and 0 <= fc < columnas:
				if matriz[ff][fc] >= matriz[f][c]:
					es_cima = False
		if es_cima:
			cimas = cimas + 1
			x = [f+1,c+1]
			posiciones.append(x)
print(cimas)
for i in posiciones:
	print(*i)
