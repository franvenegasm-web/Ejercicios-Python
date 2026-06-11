
print("\n** Registro Estudiantes **")
estudiantes = {
}

for i in range(5):
    nombre = input(f"Ingrese nombre del estudiante N°{i+1}: ")
    notas_estudiante = []
    
    for j in range(3):
        notas = float(input(f"Ingrese nota N°{j+1}: "))
        notas_estudiante.append(notas)
    estudiantes[nombre] = notas_estudiante
        
mejor_estudiante = ""
mayor_promedio = 0

for clave in estudiantes:
    notas = estudiantes[clave]
    promedio = round(sum(notas)/len(notas),1)
    
    print(f"{clave}: {notas} | Promedio: {promedio}")
    
    if promedio > mayor_promedio:
        mayor_promedio = promedio
        mejor_estudiante = clave

print(f"\nEl promedio mayor es de {mejor_estudiante}, con un {mayor_promedio}")

#"Pedro": [4.7, 5.6, 6.2],
#"Javier": [5.5, 6.1, 4.5],
#"Sofia": [6.5, 5.7, 5],
#"Bernardo": [5.4, 6.7, 5.2],
#"Mauricio": [4.4, 3.8, 5.5]