# Ejercicio 120: Calculadora (Olimpiada Informática de Las Palmas 2023, P1) - repaso de memoria
# Calcula la suma, resta, multiplicación o división entera (sin decimales) de dos enteros; dividir entre 0 da ERROR.
# Ejemplo: -10 33 * → -330 | -7 2 / → -3 | -80 0 / → ERROR
# Tiempo: 11 minutos (la primera vez fueron 27)

entrada = input().split()
n = int(entrada[0])
n1 = int(entrada[1])
if entrada[2] == "+":
	print(n+n1)

elif entrada[2] == "-":
	print(n-n1)
elif entrada[2] == "*":
	print(n*n1)
elif entrada[2] == "/":
	if n1 == 0:
		print("ERROR")
	else:
		print(int(n/n1))
