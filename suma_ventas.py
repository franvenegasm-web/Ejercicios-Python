
print("\n** Ventas **")
ventas = {
    "Enero": 120000,
    "Febrero": 150000,
    "Marzo": 180000
}

for clave in ventas:
    print(clave, ":", ventas[clave])

suma = sum(ventas.values())

print(f"\nTotal de ventas: {suma}")