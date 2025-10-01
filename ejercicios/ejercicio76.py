# Nivel 9
# Ejercicio 76: Implementar una función que calcule el máximo común divisor (MCD) de una lista de números.
def mcd_lista(nums):
    from math import gcd
    from functools import reduce
    return reduce(gcd, nums)
nums = [int(x) for x in input("Números separados por espacio: ").split()]
print(f"MCD de la lista: {mcd_lista(nums)}")
