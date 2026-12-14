# Ejercicio 129: Matrícula española (repaso de la ficha 2: validar con lista blanca)
# Varias líneas; cada una debería ser una matrícula. Es válida si tiene exactamente
# 7 caracteres, los 4 primeros son cifras del 0 al 9 y los 3 últimos son letras
# mayúsculas consonantes (sin vocales, sin Ñ y sin Q).
# Para cada línea muestra VALIDO o ERROR.
# Ejemplo: 1234BCD → VALIDO | 1234ABC → ERROR | 1234bcd → ERROR | 9999QRT → ERROR
# Tiempo: 21 minutos (con pistas)

import sys
import string
letras = "" 
for i in string.ascii_uppercase:
	if i not in "AEIOUQ":
		letras = letras + i 
for linea in sys.stdin:
	linea = linea.strip("\n")
	
 
	if len(linea) == 7 and all(linea[p] in string.digits for p in range(0,4)) and all(linea[p] in letras for p in range(4,7)):
		print("VALIDO")
	else:
		print("ERROR")
