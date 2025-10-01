# Nivel 4
# Ejercicio 37: Verificar si una frase es un palíndromo (ignorando espacios y mayúsculas).
frase = input("Frase: ").replace(" ", "").lower()
if frase == frase[::-1]:
    print("Es palíndromo")
else:
    print("No es palíndromo")
