# Ejercicio 158: El marco (repaso de la ficha 14: salida y estrategia)
# Lee varias líneas de texto y las muestra dentro de un marco de "#", con el ancho
# de la línea más larga. Al final muestra "Lineas: N, ancho: M".
# Ejemplo: hola / olimpiada / de Python → marco de 13 de ancho y "Lineas: 3, ancho: 9"
# Tiempo: 26 minutos (con una pista)

import sys
linea = sys.stdin.read().splitlines()

lista = []

for i in linea:
	lista.append(len(i))

print("#" * (max(lista) + 4))

for i in linea:
	
	a = "# " + i + " #"
	b = (max(lista)+4) - len(a)
	if b == 0:
		print(a)
	else:
		print(a[:-1] + ( b * " ") + "#" )	 

print("#" * (max(lista) + 4))

print(f"Lineas: {len(linea)}, ancho: {max(lista)}")
