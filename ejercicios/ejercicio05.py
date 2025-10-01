# Nivel 1
# Ejercicio 5

# Escribe un programa que calcule el área y el perímetro de un círculo (radio ingresado por el usuario).
import math
radio = float(input("Radio del círculo: "))
area = math.pi * radio ** 2
perimetro = 2 * math.pi * radio
print(f"Área: {area}")
print(f"Perímetro: {perimetro}")
