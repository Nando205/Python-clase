# 1. Crea la variable usuario (ponle "NandoBit")
usuario = "NandoBit"

# 2. Guarda la longitud en una variable llamada 'largo'
largo = len(usuario)

# 3. Usa un IF para verificar las reglas:
if largo > 3 and largo<10 :
    print(" el acceso concedido al sistema " , usuario)
else :
    print(" el rror el nombre debe tener entre 4 y 9 caracteres")

print("longitud total detectada :",largo)


# Si largo es mayor a 3 Y largo es menor a 10:
#    Imprime: "Acceso concedido al sistema, [usuario]"
# Si no:
#    Imprime: "Error: El nombre debe tener entre 4 y 9 caracteres"

# 4. PLUS: Imprime también cuántos caracteres le faltaron o le sobraron