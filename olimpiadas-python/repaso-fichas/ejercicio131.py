# Ejercicio 131: Arregla el código (repaso de la ficha 3: los fallos tontos)
# Código dado con 7 fallos tontos, arreglado.
# La primera línea tiene un número n; después vienen n líneas con un número entero cada una.
# Muestra el número mayor y cuántos números pares hay, separados por un espacio.
# Ejemplo: 5 / 3 / -8 / 10 / 7 / -2 → 10 3 | 3 / -5 / -1 / -9 → -1 0
# Tiempo: 12 minutos (con pistas)

import sys
linea = sys.stdin.read().split("\n")
#linea = linea.strip()
n = int(linea[0])
mayor = -9999999999999999999999999999999999999999
pares = 0
for i in range(1, n+1):
	numero = int(linea[i])
	if numero > mayor:
		mayor = numero
	if numero % 2 == 0:
		pares = pares + 1
print(mayor, pares)
