# Ejercicio 155: La raíz digital (repaso de la ficha 13: recursión)
# Varias líneas con un entero n (0 <= n <= 10^18). Suma sus cifras una y otra vez
# hasta que quede una sola cifra. Con dos funciones recursivas, sin for ni while dentro.
# Ejemplo: 38 → 2 | 0 → 0 | 99999 → 9 | 123456789 → 9
# Tiempo: 31 minutos

import sys
for linea in sys.stdin:
	linea = linea.rstrip("\n")
	
	def sumadetodo(n):
		
		if n // 10 == 0:
			return(n)
		else:
			return n % 10 + sumadetodo(n // 10)

		 		

	def numero(n):
		if len(str(n)) == 1:
			print(n)
		else:
			numero(sumadetodo(n))

	
	numero(int(linea))		
