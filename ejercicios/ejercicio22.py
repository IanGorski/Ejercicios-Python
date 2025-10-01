# Nivel 3
# Ejercicio 22: Contar cuántas veces aparece una letra en una frase.
frase = input("Frase: ").lower()
letra = input("Letra a buscar: ").lower()
conteo = frase.count(letra)
print(f"La letra '{letra}' aparece {conteo} veces.")
