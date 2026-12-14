# Ejercicio 125: Suma de cada fila (repaso de la ficha 1: cómo leer la entrada)
# La primera línea tiene un número n; después vienen n líneas con n números enteros.
# Muestra la suma de cada fila, una por línea.
# Ejemplo: 3 / 1 2 3 / 4 5 6 / -1 0 10 → 6, 15, 9
# Tiempo: 18 minutos (con pistas)

import sys 
linea = sys.stdin.read().split("\n")
n = int(linea[0])

for i in range(1,n+1):
	numeros = list(map(int, linea[i].split()))
	print(sum(numeros))
