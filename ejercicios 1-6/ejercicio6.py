# 6) Dada una lista, imprimirla al revés.
# La variable "lista" se puede cambiar por cualquier otra lista

lista = [1, 2, 3, 4, 5]
print(lista[::-1])

# Martu: Muy bien! Investigá si existe alguna función de python que te permita invertir la lista directamente, sin usar slicing... :)

#modificacion:
# Opción 1: función reversed()
# reversed() es una función de Python que recorre la lista en orden inverso.
# Devuelve un iterador, por eso se usa list(...) para convertirlo en lista.
lista = [1, 2, 3, 4, 5]
lista_invertida = list(reversed(lista))
print(lista_invertida) 
print(lista)      #ej sin invertir      

# Opción 2: método reverse()
# reverse() invierte la lista directamente "en el lugar" (modifica la lista original)..
lista = [1, 2, 3, 4, 5]
lista.reverse()
print(lista)  

# Martu: Excelentes ambas soluciones!