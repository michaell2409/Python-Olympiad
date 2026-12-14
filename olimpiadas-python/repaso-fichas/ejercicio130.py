# Ejercicio 130: Número entero bien escrito (repaso de la ficha 2: validar con lista blanca)
# Varias líneas; cada una debería ser un número entero bien escrito. Es válido si
# opcionalmente empieza por un solo signo "-", después tiene al menos una cifra
# (todo cifras del 0 al 9) y no tiene ceros a la izquierda ("0" vale; "007" y "-0" no).
# Para cada línea muestra VALIDO o ERROR.
# Ejemplo: 42 → VALIDO | -17 → VALIDO | 0 → VALIDO | 007 → ERROR | -0 → ERROR | --5 → ERROR
# Tiempo: 28 minutos (en dos ratos, con pistas)

import sys
import string  
for linea in sys.stdin:
	signo = False
	linea = linea.strip("\n")
	if len(linea) >= 1 and linea[0] == "-":
		cirfas = linea[1:]
		signo = True
	else:
		cirfas = linea
	if len(cirfas) >= 1 and all(p in string.digits for p in cirfas):
		if cirfas[0] == "0":
			if len(cirfas) == 1 and signo == False: 
				print("VALIDO") 
			else:
				print("ERROR")
				continue
		else:
			print("VALIDO")		

	else:
		print("ERROR")	 		
