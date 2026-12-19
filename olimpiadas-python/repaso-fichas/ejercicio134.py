# Ejercicio 134: Triángulo de ida y vuelta (repaso de la ficha 4: range)
# Entrada: un entero n. Dibuja un triángulo que crece (fila i: del 1 al i)
# y después uno que decrece (de "n ... 1" hasta "1").
# Ejemplo: 3 → 1 / 1 2 / 1 2 3 / 3 2 1 / 2 1 / 1
# Tiempo: 34 minutos (con pistas)

entrada = int(input())
lista1 = []

for i in range(1, entrada+1):
	lista1.append(i)
	print(*lista1)
print(*lista1[::-1])
for i in range(entrada-1, -1, -1):
	lista1.pop(i)
	if lista1 != []:
		print(*lista1[::-1])
