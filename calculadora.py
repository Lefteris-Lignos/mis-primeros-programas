numero1 = float(input("Primer número: "))
numero2 = float(input("Segundo número: "))

print("Suma:", numero1 + numero2)
print("Resta:", numero1 - numero2)
print("Multiplicación:", numero1 * numero2)
print("División:", numero1 / numero2)
print("División entera:", numero1 // numero2)
print("Residuo:", numero1 % numero2)
print("Potencia:", numero1 ** numero2)

funciones.py:

python
def area_circulo(radio):
    return 3.14159 * radio ** 2

def es_par(numero):
    return numero % 2 == 0

def letra(promedio):
    if promedio >= 90:
        return "A"
    elif promedio >= 80:
        return "B"
    elif promedio >= 70:
        return "C"
    else:
        return "D"

print(area_circulo(20))
print(es_par(20))
print(letra(77.5))
