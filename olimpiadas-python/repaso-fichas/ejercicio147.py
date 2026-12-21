# Ejercicio 147: Las dos diagonales (repaso de la ficha 10: recorrer matrices)
# Primera línea: n; después una matriz cuadrada de n x n enteros.
# Muestra la suma de la diagonal principal, la de la secundaria y la diferencia
# entre ambas en positivo, cada una en su línea.
# Ejemplo: 3 / 1 2 3 / 4 5 6 / 7 8 10 → 16 / 15 / 1
# Tiempo: 24 minutos

import sys
linea = sys.stdin.read().splitlines()
matriz = []
n = int(linea[0])
o = n - 1
diagonal_principal = 0
diagonal_secundaria = 0 
for i in range(n):
	q = []
	m = linea[i+1].split()
	for e in m:
		q.append(int(e))
	matriz.append(q)
for i in range(n):
	diagonal_principal = diagonal_principal + matriz[i][i]
for i in range(n):
	diagonal_secundaria = diagonal_secundaria + matriz[i][o]
	o = o - 1
uwu = [diagonal_principal, diagonal_secundaria]	
print(diagonal_principal)	 
print(diagonal_secundaria)
print((max(uwu) - min(uwu)))
