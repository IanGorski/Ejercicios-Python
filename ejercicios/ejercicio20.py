# Nivel 2
# Ejercicio 20: Calcular el producto de los números de una lista ingresada por el usuario.
nums = input("Números separados por espacio: ").split()
producto = 1
for n in nums:
    producto *= float(n)
print(f"El producto es: {producto}")
