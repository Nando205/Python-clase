### anidadas
print( " MENU DE OPCIONES")
print(" para convertir numero a palabra (1) , para convertir palabra a numero (2)")

conversor = int(input(" ingrese la opcion"))

if conversor  == 1 :
    print(" numero a palabra ")
    opcion = int(input(" cual es el numero q desea convertir a palabra "))
    if opcion  ==  1:
        print(" es uno")
    elif opcion == 2 :
        print(" es dos ")
    elif opcion == 3 :
        print(" es tres")
    elif opcion == 4 :
        print(" es cuatro " )
    else :
        print(" fin")
elif conversor == 2 :
    print(" palabra a numero ")
    opcion_uno = str (input(" ingrese  la palabra q desea convertir a numero"))
    if opcion_uno  == " uno ":
        print(" el numero es 1")
    elif opcion_uno == " dos" :
        print(" el numero es 2")
    elif opcion_uno == " tres":
        print(" el numero es 3")
    elif opcion_uno == " cuatro":
        print(" el numero es cuatro ")
    else :
        print(" fin")

        

