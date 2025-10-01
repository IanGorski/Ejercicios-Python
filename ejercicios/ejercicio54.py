# Nivel 6
# Ejercicio 54: Calcular la cantidad de palabras que empiezan con vocal en una frase.
frase = input("Frase: ").lower().split()
vocales = 'aeiou'
cont = sum(1 for palabra in frase if palabra and palabra[0] in vocales)
print(f"Palabras que empiezan con vocal: {cont}")
