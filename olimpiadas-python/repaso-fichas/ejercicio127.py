# Ejercicio 127: Palabras por línea (repaso de la ficha 1: cómo leer la entrada)
# La entrada tiene varias líneas de texto (no se sabe cuántas).
# Para cada línea, muestra cuántas palabras tiene (separadas por espacios).
# Ejemplo: hola que tal → 3 | python → 1 | la olimpiada es en enero → 5
# Tiempo: 11 minutos

import sys
import string  
for linea in sys.stdin:
	linea = linea.split()
	print(len(linea))
