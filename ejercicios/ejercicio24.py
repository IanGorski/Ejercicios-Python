# Nivel 3
# Ejercicio 24: Verificar si una palabra es palíndromo.
palabra = input("Palabra: ").lower()
if palabra == palabra[::-1]:
    print("Es palíndromo")
else:
    print("No es palíndromo")
