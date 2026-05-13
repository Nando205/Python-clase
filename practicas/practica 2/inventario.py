Nombre_Archivo=input("ingrese el nombre del archivo: ejem backup_2026_inventario.zip ")
Resultado= 0
Extraer=""

Resultado=Nombre_Archivo.endswith(".zip")
conteo= conteo_guiones=Nombre_Archivo.count("_")


Extraer=Nombre_Archivo[0:6]
if Extraer=="backup" :
    print(f"\n{Nombre_Archivo} comienza con la subcadena 'backup': {Resultado}")
else:
    print(f"\n{Nombre_Archivo} no comienza con la subcadena 'backup': {Resultado}")




print(f"\n{Nombre_Archivo} termina con la subcadena '.zip': {Resultado}")

