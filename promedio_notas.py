
print("\n** Notas **")
notas = {
    "Matemáticas": 5.5,
    "Programación": 6.2,
    "Base de Datos": 4.8
}

for clave in notas:
    print(clave, ":", notas[clave])

promedio = round(sum(notas.values())/len(notas),1)

print(f"\nPromedio: {promedio}")

