print(
    """
EJERCICIO 1: Cree un bucle For de Python.
---------------------------------------------------------------------------------------------------------------------------
"""
)

lista = [1,2,3,4,5,6,7,8,9]

for numero in lista:
    print(numero)


print(
    """
EJERCICIO 2: Cree una función de Python llamada suma que tome 3 argumentos y devuelva la suma de los 3.
---------------------------------------------------------------------------------------------------------------------------
"""
)

def suma(num1,num2,num3):
    resultado_suma = num1 + num2 +num3
    return resultado_suma

print(suma(1,2,3))



print(
    """
EJERCICIO 3: Cree una función lambda con la misma funcionalidad que la función de suma que acaba de crear.
---------------------------------------------------------------------------------------------------------------------------
"""
)

suma = lambda num1,num2,num3: num1+num2+num3
print(suma(4,5,6))


print(
    """
EJERCICIO 4: Utilizando la siguiente lista y variable, determine si el valor de la variable coincide o no con un valor de la lista. *Sugerencia, si es necesario, utilice un bucle for in y el operador in.

nombre = 'Enrique'

lista_nombre = 'Jessica', 'Paul', 'George', 'Henry', 'Adán'
---------------------------------------------------------------------------------------------------------------------------
"""
)

nombre = 'Enrique'

lista_nombre = ['Jessica', 'Paul', 'George', 'Henry', 'Adán']


if nombre in lista_nombre:
    print(f"{nombre} estaba en la lista")
else:
    print(f"{nombre} no esta en la lista")