# Ejercicio 137: Suma limpia (repaso de la ficha 5: decimales y divisiones)
# Una línea con varios números decimales. Muestra su suma: si es un número entero,
# sin decimales; si no, con exactamente 2 decimales.
# Ejemplo: 2.5 1.5 → 4 | 3 4.25 → 7.25 | 0.4 2.2 2.2 2.2 → 7 | 0.1 0.2 → 0.30
# Tiempo: 36 minutos (con pistas)

entrada = list(map(float, input().split()))
  
suma = round(sum(entrada),10) 
if suma.is_integer():
	print(int(suma))
else:
	print(f"{suma:.2f}")
