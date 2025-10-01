# Nivel 2
# Ejercicio 13: Contar cuántas vocales tiene una palabra ingresada por el usuario.
palabra = input("Palabra: ").lower()
vocales = sum(1 for c in palabra if c in "aeiou")
print(f"Cantidad de vocales: {vocales}")
