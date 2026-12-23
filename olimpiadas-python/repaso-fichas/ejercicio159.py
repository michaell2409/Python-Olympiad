# Ejercicio 159: El primer repetido (repaso de la ficha 14: salida y estrategia)
# Lee n (hasta 200000) y n enteros. Muestra el primer número que ya había salido antes,
# la posición donde salió por primera vez y la posición donde se repite (desde 1).
# Si no se repite ninguno, muestra NO. Tiene que tardar menos de 1 segundo.
# Ejemplo: 7 / 5 3 8 3 5 8 1 → 3 2 4
# Tiempo: 46 minutos (con una pista: buscar en un diccionario en vez de en una lista)

import sys
linea = sys.stdin.read().splitlines()

trozos = linea[1].split()
lista = []
dicionario = {}

for i in range(len(trozos)):
	if trozos[i] in dicionario:
		
		print(trozos[i], (lista.index(trozos[i])+1), len(lista) + 1)
		sys.exit()


	lista.append(trozos[i])
	dicionario[trozos[i]] = trozos[i] 
print("NO")
