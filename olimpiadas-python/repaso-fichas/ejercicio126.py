# Ejercicio 126: Total de la tabla (repaso de la ficha 1: cómo leer la entrada)
# La primera línea tiene dos números n y m; después vienen n líneas con m números enteros.
# Muestra la suma de todos los números de la tabla.
# Ejemplo: 2 4 / 1 2 3 4 / 10 -5 0 1 → 16
# Tiempo: 12 minutos (con pistas)

import sys
linea = sys.stdin.read().split("\n")
numeros = linea[0].split()
n1 = int(numeros[0])
n2 = int(numeros[1])
total = 0 
for i in range(1,n1+1):
	numeros = list(map(int, linea[i].split()))
	total = total + sum(numeros)
print(total)
