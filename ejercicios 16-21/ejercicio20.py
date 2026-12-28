# 20. Clasificación de triángulos
# Enunciado:
# Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
# - No forman un triángulo válido.
# - Forman un triángulo equilátero.
# - Forman un triángulo isósceles.
# - Forman un triángulo escaleno.
# Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

#a = 5
#b = 2
#c = 4

# Primero verifico si NO es válido: algún lado <= 0 o algún lado no cumple la condición
#if a <= 0 or b <= 0 or c <= 0 or a >= b + c or b >= a + c or c >= a + b:
  #  print("No forman un triángulo válido")
#elif a == b and b == c:
   # print("Triángulo equilátero")
#elif a == b or a == c or b == c:
 #   print("Triángulo isósceles")
#else:
#    print("Triángulo escaleno")

# Martu: Muy bien!! Como alternativa, resolvé las condiciones que indican qué tipo de triángulo forman los lados
# ABC usando conjuntos.

a = 3
b = 4
c = 5

if a <= 0 or b <= 0 or c <= 0 or a >= b + c or b >= a + c or c >= a + b:
    print("No forman un triángulo válido")
else:

    lados = {a, b, c}

    if len(lados) == 1:
        print("Triángulo equilátero")   
    elif len(lados) == 2:
        print("Triángulo isósceles")   
    else:
        print("Triángulo escaleno")     

#asi?

# Martu: Excelente!!! :)