# Ejercicio 132: Capicúa con fallos (repaso de la ficha 3: los fallos tontos)
# Código dado con 6 fallos tontos, arreglado.
# Varias líneas con una palabra cada una. Muestra SI si la palabra es capicúa
# sin distinguir mayúsculas de minúsculas, y NO si no lo es. Una línea vacía da NO.
# Ejemplo: Ana → SI | Python → NO | RadaR → SI | (línea vacía) → NO
# Tiempo: 13 minutos (con pistas)

import sys
for linea in sys.stdin:
	linea = linea.rstrip("\n")
	linea = linea.lower()
	if len(linea) == 0:
		print("NO")
	else:	
		alreves = linea[::-1]
		if linea == alreves:
			print("SI")
		else:
			print("NO")
