# Nivel 3
# Ejercicio 23: Calcular la suma de los dígitos de un número.
num = input("Número: ")
suma = sum(int(d) for d in num if d.isdigit())
print(f"La suma de los dígitos es: {suma}")
