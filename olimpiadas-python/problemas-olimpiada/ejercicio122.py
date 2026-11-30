# Ejercicio 122: El compresor de Yeray (IV Olimpiada Informática de Tenerife 2026, P5)
# Por cada pareja de líneas (C o D + texto) comprime con RLE (aaab → a3b1) o descomprime (a10 → aaaaaaaaaa),
# mostrando ERROR si la operación o el texto no son válidos.
# Ejemplo: C aaabbbccc → a3b3c3 | D a3b → ERROR
# Tiempo: unas 2 horas y 45 minutos (repartido en tres días; aprendí el puntero con un while dentro de otro)

import sys
import string
letras = string.ascii_lowercase
letras1 = letras + string.digits
linea = sys.stdin.read().split("\n")
pos = 0
while pos + 1 < len(linea):
	 
	operacion = linea[pos]
	texto = linea[pos+1]
	if operacion == "D":
		if len(texto) == 0 or texto[0] not in letras or any(p not in letras1 for p in texto):
			print("ERROR")
		else:
			i = 0
			resultado = ""
			error = False
			while i < len(texto):
				letra = texto[i]
				i = i + 1 
				numero = ""
				while i < len(texto) and texto[i].isdigit():
					numero = numero + texto[i]
					i = i + 1
				if numero == "":
					error = True
					break	
				resultado = resultado + (letra * int(numero))	     
			if error:
				print("ERROR")
			else:
				print(resultado)						    





	elif operacion == "C":
		if len(texto) == 0 or any(p not in letras for p in texto):
			print("ERROR")
		else:
			e = 0
			resultado = ""
			while e < len(texto):
				letra = texto[e]
				contador = 0
				while e < len(texto) and texto[e] == letra:
					contador = contador + 1 
					e = e + 1
				resultado = resultado + letra + str(contador)
			print(resultado)		



	else:
		print("ERROR")  
	
	pos = pos + 2
