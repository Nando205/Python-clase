entrada= input("ingrese codigo")
codigo_limpio=""
indice=0
total=len(entrada)

while indice<total:
    caracter=entrada[indice]

    if caracter =="." :
        indice +=1
        continue
    elif caracter==" ":
        codigo_limpio += "_"
    else :
        codigo_limpio+=caracter
    indice+=1
print(codigo_limpio)
print({len(codigo_limpio)})

