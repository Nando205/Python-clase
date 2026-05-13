## ejercicio 3
# desarollar un programa que solicite tres numeros enteros
# desde te clado al usuario , posteriormente , el prorgrama debera
# debera determinar e indicar a traves de un mensaje en pantalla ,
# cual de los tres numeros es el mas grande 
# el mensaje en pantalla debera mostrar el numero que resulto ser el mas grande
# de los tres , ejemplo " el numero 10 es el mas grande de los tres "


print( " determinar cual de los tres numeros son mas grandes ")
variable1= int(input(" ingrese el primer numero"))
variable2= int(input(" ingrese el segundo numero"))
variable3= int(input(" ingrese el tercero numero"))

if variable1 > variable2 and variable2 > variable3 :
    print(" el numero ", variable1 , " es el numero mas grande de los tres ")
else :
    if variable2  > variable3 :
        print(" el numero " , variable2 , " el numero mas grande de los tres ")
    else :
        print(" el numero " , variable3 , " el numero mas grande de los tres ")
