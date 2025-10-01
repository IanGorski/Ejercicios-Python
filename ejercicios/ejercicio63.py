# Nivel 7
# Ejercicio 63: Verificar si una cadena es un isograma (no repite letras).
cadena = input("Cadena: ").lower().replace(" ", "")
if len(set(cadena)) == len(cadena):
    print("Es isograma")
else:
    print("No es isograma")
