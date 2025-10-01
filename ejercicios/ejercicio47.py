# Nivel 5
# Ejercicio 47: Contar cuántas vocales tiene una frase.
frase = input("Frase: ").lower()
vocales = sum(1 for c in frase if c in 'aeiou')
print(f"Cantidad de vocales: {vocales}")
