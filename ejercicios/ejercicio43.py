# Nivel 5
# Ejercicio 43: Calcular la suma de los dígitos de un número entero.
num = input("Número: ")
suma = sum(int(d) for d in num if d.isdigit())
print(f"La suma de los dígitos es: {suma}")
