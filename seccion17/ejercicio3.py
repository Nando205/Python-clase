codigo_producto = input(" ingrese codigo de producto ")
indice = 0
total= len(codigo_producto)
while indice < total :
    caracter = codigo_producto[indice]
    if caracter == " " :
        indice +=1
        continue
    if caracter== "#":
        break
    print(" caracter valido",caracter)
    indice+=1
print("longitud original de texto", total)



