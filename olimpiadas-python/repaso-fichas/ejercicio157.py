# Ejercicio 157: Códigos que suman (repaso de la ficha 13: recursión)
# Lee n y s (1 <= n <= 8) y muestra, de menor a mayor, todos los códigos de n cifras
# formados con 1, 2 y 3 cuya suma de cifras sea exactamente s.
# Ejemplo: 2 4 → 13 / 22 / 31
# Tiempo: 32 minutos (sin pistas)

a, b = map(int, input().split())
def numero(a, n, b):
	if len(a) == n:
		if sumadetodo(int(a)) == b: 
			print(a)
	else:
		numero(a + "1", n, b)	
		numero(a + "2", n, b)	
		numero(a + "3", n, b)
def sumadetodo(a):
	if a == 0:
		return 0

	return a % 10 + sumadetodo(a // 10)  


numero("", a, b)
