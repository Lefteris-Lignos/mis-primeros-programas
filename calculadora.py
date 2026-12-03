nombre = "Lefteris"
edad= 29
print("hola me llamo",nombre)
print("tengo",edad,"años")
print("Mi meta es ser ingeniero en AI")

precio = 500
descuento = 0.20

precio_final = precio - precio * descuento
print("Precio final:",precio_final)
print(type(precio_final))


def es_par(numero):
     return numero % 2 == 0

print(es_par(20))
print(es_par(13))


def letra(promedio):
    if promedio >= 90:
       return "A"
    elif promedio >= 80:
       return "B"
    elif promedio >= 70:
       return "C"
    else:
       return "D"

print(letra(96))
print(letra(77.5))
print(letra(50))

promedio = 77.5


letra_final = letra(promedio)
print("Letra:", letra_final)


def area_circulo(radio):
    return 3.14159 * radio ** 2

print(area_circulo(20))


def saludar():
   print("Hola, Lefteris")

saludar()
saludar()
