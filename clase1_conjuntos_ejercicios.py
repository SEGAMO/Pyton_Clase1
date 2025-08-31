"""Ejercicio 1 
Dados dos conjuntos, A y B, escribe un programa en Python que imprima los
elementos que se encuentran en A o en B, o en ambos."""
print("ejercicio 1 : ")
a={1,2,3,4,5}
b={4,5,6,7,8,9}
print("elementos en A : ", a )
print("elementos en B : ", b )
print("elementos en ambos : ",a|b)

"""Ejercio 2 
Dados dos conjuntos, A y B, escribe un programa en Python que imprima los
elementos que se encuentran en A y en B"""
print("ejercicio 2 : ")
print("elementos en comun entre A y B : ", a&b)

"""Ejercicio 3
Dados dos conjuntos, A y B, escribe un programa en Python que imprima el
conjunto de los elementos que se encuentran en A o en B, pero no en ambos"""
print("ejercicio 3 : ")
print("elementos no compartidos entre A y B :  ",a.symmetric_difference(b))

"""Ejercicio 4
Dados un conjunto, A, escribe un programa en Python que imprima si el conjunto es
un subconjunto de otro conjunto, B."""
print("ejercicio 4 : ")
print("A es sub-conjunto de B : ", a.issubset(b))

"""Ejercicio 5
Dados un conjunto, A, escribe un programa en Python que imprima el número de
elementos del conjunto."""
print("ejercicio 5 : ")
print("cantidad de elementos en A : ", len(a))