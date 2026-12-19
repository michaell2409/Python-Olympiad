# Ejercicio 140: Todos los divisores (repaso de la ficha 7: primos y divisores)
# Varias líneas con un entero n (1 <= n <= 10^12). Para cada n, muestra todos
# sus divisores de menor a mayor. Tiene que tardar menos de 1 segundo.
# Ejemplo: 12 → 1 2 3 4 6 12 | 1 → 1 | 36 → 1 2 3 4 6 9 12 18 36
# Tiempo: 22 minutos (con pistas)

import sys
for linea in sys.stdin:
	linea = linea.rstrip("\n")
	linea = int(linea)
	lista = [1]
	if linea != 1:
		lista.append(linea)
	
	e = 2
	while e * e <= linea:
		if linea % e == 0:
			lista.append(e)
			if e != linea // e:
				lista.append(linea//e)


		e = e + 1
	lista = sorted(lista)	
	print(*lista)
