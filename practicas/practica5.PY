print(" ingrese los 3 numeros")
numero = int (input(" ingrese numero "))
numero2 = int (input(" ingrese numero "))
numero3 = int (input(" ingrese numero "))

if numero > numero2 and numero > numero3 :
    print(" el numero " , numero , " es el numero mas grande los tres ")
else :
    if numero2 > numero3 :
        print(" el numero" , numero2 , " es el numero mas grande")
    else :
        print(" el numero" , numero3 , " es el numero mas grande")