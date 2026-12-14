# Ejercicio 128: Teléfonos válidos (repaso de la ficha 2: validar con lista blanca)
# Varias líneas; cada una debería ser un teléfono. Es válido si tiene exactamente
# 9 caracteres, todos son cifras del 0 al 9 y la primera es 6, 7, 8 o 9.
# Para cada línea muestra VALIDO o ERROR.
# Ejemplo: 612345678 → VALIDO | 512345678 → ERROR | 6123a5678 → ERROR
# Tiempo: 9 minutos (con pistas)

import sys
import string
for linea in sys.stdin:
	linea = linea.strip("\n")
	if  len(linea) == 9 and linea[0] in ("6789") and  all(p in "1234567890" for p in linea):
		print("VALIDO")
	else:
		print("ERROR")
