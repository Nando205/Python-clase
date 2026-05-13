Nombre_Producto = input("Ingrese el nombre del producto: ")
# 1. Corregido: Empezamos realmente vacío
Nuevo_Nombre = "" 
indice = 0

while indice < len(Nombre_Producto):
    letra = Nombre_Producto[indice]
    
    if letra == ".":
        pass # No hacemos nada, el punto desaparece
    elif letra == " ":
        Nuevo_Nombre += "-"
    else:
        Nuevo_Nombre += letra

    indice += 1

# 2. Mostramos el resultado
print(f"Nombre limpio: {Nuevo_Nombre}")
total_limpio = len(Nuevo_Nombre)
print(f"Longitud final: {total_limpio}")

# 3. REGLA DEL CLIENTE: Alerta de seguridad
if total_limpio > 10:
    print("¡Atención! Nombre muy largo")