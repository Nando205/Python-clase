usuario = input(" ingrese el usuario ")
indice = 0
total = len(usuario)

while indice < total:
    letra = usuario[indice]
    print(f"Letra {indice}: {letra}")
    indice += 1
print(total)




usuario = input("Ingrese el nuevo usuario: ")
indice = 0
total = len(usuario)


while indice < total:
    letra = usuario[indice]
    
    # REGLA: Si la letra es un espacio " ", saltar a la siguiente vuelta
    if letra == " ":
        indice += 1 # ¡No olvides sumar aquí también para no quedar en bucle infinito!
        continue
    
    print(f"Procesando carácter: {letra}")
    indice += 1

print(f"Proceso terminado para el usuario de {total} caracteres.")