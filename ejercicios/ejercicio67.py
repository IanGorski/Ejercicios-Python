# Nivel 7
# Ejercicio 67: Verificar si una lista es palíndroma.
nums = input("Números separados por espacio: ").split()
if nums == nums[::-1]:
    print("Es palíndroma")
else:
    print("No es palíndroma")
