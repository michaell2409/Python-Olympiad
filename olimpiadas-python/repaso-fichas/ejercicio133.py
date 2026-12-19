# Ejercicio 133: Tres recorridos (repaso de la ficha 4: range)
# Una línea con dos enteros a y b (a <= b). Muestra en tres líneas:
# los números de a a b, los de b a a hacia atrás, y los pares entre a y b.
# Ejemplo: 3 8 → 3 4 5 6 7 8 / 8 7 6 5 4 3 / 4 6 8
# Tiempo: 13 minutos

entrada = list(map(int, input().split()))
lista1 = []
lista2 = []
lista3 = []

for i in range(entrada[0], entrada[1]+1):
	lista1.append(i)
for i in range(entrada[1], entrada[0]-1, -1):
	lista2.append(i)
for i in range(entrada[0], entrada[1]+1):
	if i % 2 == 0:
		lista3.append(i)
print(*lista1)
print(*lista2)
print(*lista3)
