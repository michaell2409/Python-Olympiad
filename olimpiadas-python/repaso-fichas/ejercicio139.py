# Ejercicio 139: Cifrado César (repaso de la ficha 6: textos y alfabetos)
# La primera línea tiene un entero k; después, varias líneas de texto.
# Cada minúscula de la a a la z se desplaza k posiciones (dando la vuelta);
# todo lo demás se queda igual.
# Ejemplo: k = 3: hola mundo → krod pxqgr | xyz → abc | k = -1: abc → zab
# Tiempo: 36 minutos (en dos ratos, con pistas)

import sys
import string 
linea = sys.stdin.read().splitlines()
k = int(linea[0])
for i in range(1,len(linea)):
	cifrado = ""
	for e in linea[i]:
		if e in string.ascii_lowercase:
			cifrado = cifrado + string.ascii_lowercase[ (string.ascii_lowercase.index(e) + int(linea[0])) % 26]
		else:
			cifrado = cifrado + e
	print(cifrado)
