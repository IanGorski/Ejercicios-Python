# Nivel 5
# Ejercicio 44: Verificar si dos cadenas son anagramas.
a = input("Primera cadena: ").replace(" ", "").lower()
b = input("Segunda cadena: ").replace(" ", "").lower()
if sorted(a) == sorted(b):
    print("Son anagramas")
else:
    print("No son anagramas")
