# Ejercicio 135: Cuenta con saltos (repaso de la ficha 4: range)
# Una línea con inicio, fin y salto (salto > 0). Cuenta desde inicio hacia fin
# de salto en salto sin pasarse de fin (hacia arriba si inicio <= fin, hacia abajo si no).
# Ejemplo: 2 11 3 → 2 5 8 11 | 10 1 4 → 10 6 2 | 5 5 2 → 5
# Tiempo: 11 minutos (con una pista)

entrada = list(map(int, input().split()))
lista = []
if entrada[0] < entrada[1]:

	for i in range(entrada[0],entrada[1]+1,entrada[2]):
		lista.append(i)
else:
	for i in range(entrada[0],entrada[1]-1,entrada[2]*-1):
		lista.append(i)		
print(*lista)
