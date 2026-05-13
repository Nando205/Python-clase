data=input("Ingrese una cadena de texto (ej: ID:9942-CAT:LAPTOP-UBI:PASILLO_A): ")
id_numero= data[0:4]
categoria= data[20:29]
categoria_al_reves= categoria[::-14]

print(f"\nEl ID es: {id_numero}")
print(f"\nLa categoría es: {categoria}")
print(f"\nLa categoría al revés es: {categoria_al_reves}")


