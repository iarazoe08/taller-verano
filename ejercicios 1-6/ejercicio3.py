## 3) Dada una lista y un elemento, imprimir la lista a partir de ese elemento.
lista = [9, 1, 3, 2, 7, 5]
elemento = 3
print(lista[lista.index(elemento):])

# Martu: Muy bien!! Como TODO bonus, podés investigar si existe alguna manera de primero verificar que el elemento al que querés acceder existe 
# en la lista antes de intentar acceder a ella, y solamente acceder si existe...