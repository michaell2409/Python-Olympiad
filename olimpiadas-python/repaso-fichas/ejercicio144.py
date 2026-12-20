# Ejercicio 144: Medias de alumnos (repaso de la ficha 8: diccionarios)
# Varias líneas con "nombre nota"; un alumno puede repetirse. Muestra cada alumno
# en orden alfabético con su media (2 decimales) y al final "MEJOR: nombre"
# (media más alta; si hay empate, el primero alfabéticamente).
# Ejemplo: ana 7 / luis 9 / ana 10 / pedro 6 / luis 8 / pedro 10 / pedro 9
#          → ana 8.50 / luis 8.50 / pedro 8.33 / MEJOR: ana
# Tiempo: 29 minutos (con pistas)

import sys
dicionario = {}
dicionario1 = {}
for linea in sys.stdin:
	linea = linea.rstrip()
	trozos = linea.split()
	if trozos[0] in dicionario:
		dicionario[trozos[0]] = dicionario[trozos[0]] + int(trozos[1])
		dicionario1[trozos[0]] = dicionario1[trozos[0]] + 1
	else:
		dicionario[trozos[0]] = int(trozos[1])
		dicionario1[trozos[0]] = 1


mejor_media = -1
mejor_nombre = ""  
for i in sorted(dicionario):
	m = dicionario[i] / dicionario1[i]
	print(i, f"{m:.2f}")
	if m > mejor_media:
		mejor_media = m
		mejor_nombre = i
print(f"MEJOR: {mejor_nombre}")
