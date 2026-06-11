
print("\n** Contador de palabras **")
contador = {}

frase = input("\nIngrese una frase: ")

palabras = frase.lower().split()

for palabra in palabras:
    if palabra in contador:
        contador[palabra] += 1
    else:
        contador[palabra] = 1 

print(contador)
print(f"\nLa frase: {frase}, tiene {len(contador)} palabras.")