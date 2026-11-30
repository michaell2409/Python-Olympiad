# Ejercicio 119: Los números de Yaiza (IV Olimpiada Informática de Tenerife 2026, P4)
# Convierte números romanos a decimales y decimales a romanos (1-3999), una conversión por línea.
# Ejemplo: XIV → 14 | 1994 → MCMXCIV
# Tiempo: 52 minutos

import sys
for entrada in sys.stdin:
	entrada = entrada.rstrip("\n")
	if entrada.isdigit():
		resultado = ""
		
		
		dicionario = {1000:"M",	900:"CM", 500:"D", 400:"CD", 100:"C", 90:"XC", 50:"L", 40:"XL", 10:"X", 9:"IX", 5:"V", 4:"IV", 1:"I"}
		n = int(entrada)

		for i in dicionario:
			while n >= i:
				resultado = resultado + dicionario[i]
				n = n - i  


		print(resultado)
	else:
		numeral = 0
		nariodicio = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
		for i in range(len(entrada)-1):
			if nariodicio[entrada[i]] >= nariodicio[entrada[i+1]]:
				numeral = numeral + nariodicio[entrada[i]]
			else:
				numeral = numeral - nariodicio[entrada[i]]
		numeral = numeral + nariodicio[entrada[len(entrada)-1]]	
		print(numeral)
