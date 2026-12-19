# Ejercicio 136: Todas las divisiones (repaso de la ficha 5: decimales y divisiones)
# Una línea con dos enteros a y b. Si b es 0 muestra ERROR; si no, en cuatro líneas:
# a // b, a % b, la división truncada hacia cero y la división con 2 decimales.
# Ejemplo: 7 2 → 3 / 1 / 3 / 3.50 | -7 2 → -4 / 1 / -3 / -3.50 | 5 0 → ERROR
# Tiempo: 17 minutos (con pistas)

entrada = list(map(int, input().split()))
lista = []
if entrada[1] == 0:
	print("ERROR")
else:
	print(entrada[0]//entrada[1])
	print(entrada[0]%entrada[1])
	a = entrada[0]/entrada[1]
	print(int(a))
	print(f"{a:.2f}")
