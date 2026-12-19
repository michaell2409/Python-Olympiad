# Ejercicio 141: Descomposición en primos (repaso de la ficha 7: primos y divisores)
# Varias líneas con un entero n (1 <= n <= 10^12). Para cada n, muestra su
# descomposición en factores primos (primo^exponente, o solo el primo si el
# exponente es 1), separados por " * ". Para 1 muestra 1. Menos de 1 segundo.
# Ejemplo: 360 → 2^3 * 3^2 * 5 | 13 → 13 | 9409 → 97^2
# Tiempo: 27 minutos (con pistas)

import sys
for linea in sys.stdin:
	linea = linea.rstrip("\n")
	n = int(linea)
	if n == 1:
		print(n)
		continue
	factores = []
	p = 2
	veces = 0 
	while p * p <= n:
		while n % p == 0:
			n = n // p
			veces = veces + 1

		if veces == 1:
			factores.append(p)
		elif veces > 1:
			factores.append(f"{p}^{veces}") 

				
		p = p + 1
		veces = 0
	if n > 1:
		factores.append(n)	
	print(*factores, sep=" * ")
