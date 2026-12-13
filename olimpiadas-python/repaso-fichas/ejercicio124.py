# Ejercicio 124: Suma por líneas (repaso de la ficha 1: cómo leer la entrada)
# Lee varias líneas, cada una con dos números enteros separados por un espacio,
# y muestra la suma de cada línea.
# Ejemplo: 3 5 → 8 | 10 -2 → 8 | 0 0 → 0
# Tiempo: 6 minutos (repaso tras 12 días sin practicar)

import sys 
for linea in sys.stdin:

	numeros = list(map(int, linea.split()))
	print(numeros[0] + numeros[1])
