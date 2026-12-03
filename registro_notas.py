cantidad = int(input("¿Cuántas notas vas a registrar? "))

notas = []

for i in range(cantidad):
    nota = float(input("Nota: "))
    while nota < 0 or nota > 100:
        print("Nota inválida, escribe una entre 0 y 100")
        nota = float(input("Nota: "))
    notas.append(nota)

promedio = sum(notas) / len(notas)

aprobadas = 0
for nota in notas:
    if nota >= 70:
        aprobadas = aprobadas + 1

if promedio >= 90:
    letra = "A"
elif promedio >= 80:
    letra = "B"
elif promedio >= 70:
    letra = "C"
else:
    letra = "D"

resumen = {
    "promedio": promedio,
    "mayor": max(notas),
    "menor": min(notas),
    "aprobadas": aprobadas,
    "letra": letra
}

print("Notas:", notas)
for clave in resumen:
    print(clave, ":", resumen[clave])
