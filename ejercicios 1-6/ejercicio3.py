## 3) Dada una lista y un elemento, imprimir la lista a partir de ese elemento.
lista = [9, 1, 3, 2, 7, 5]
elemento = 3
print(lista[lista.index(elemento):])

# Martu: Muy bien!! Como TODO bonus, podés investigar si existe alguna manera de primero verificar que el elemento al que querés acceder existe 
# en la lista antes de intentar acceder a ella, y solamente acceder si existe...

#modificacion:
lista = [4, 8, 3, 2, 7, 5]
elemento = 3

# elemento in lista: devuelve True si el elemento está en la lista, y False si no está.
print(elemento in lista)

# Para hacerlo solamente si existe:
if elemento in lista:
    print(lista[lista.index(elemento):])
else:
    print("El elemento no está en la lista")

# Martu: Genial!! Si quisieras optimizar el código, podrías guardar en una variable el "elemento in lista", y usar esa variable para el 
# print y para el if :). 