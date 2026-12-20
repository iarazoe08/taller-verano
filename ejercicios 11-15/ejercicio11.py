# 11) Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final.
# El valor de N es menor a la longitud de la lista.
# Si la lista está vacía o tiene un único elemento, debe quedar igual.

lista = [10, 20, 30, 40, 50]
N = 3

print(lista[N:] + lista[:N])  

# Martu: Bien!!