print("menu de opciones : ")
print (" presiona 1 para convertir de numero a palabra")
print (" presiona 2 para convertir de palabra a numero ")

opcion = int ( input ( "¿cual es tu opcion deseada?"))
if opcion == 1 :
   print(" conversor de numero a palabra")
   opcion_uno = int (input(" cual es el numero que deseas converitr a palabra : "))
   if opcion_uno == 1 :
       print(" el numero es " "uno")
   elif opcion_uno== 2 :
       print(" el numero es un " " dos ")
   elif opcion_uno == 3 :
       print(" el numero es ""TRES")
   elif opcion_uno == 4 :
       print(" el numero es ""CUATRO")
   else :
       print(" el numero selccionado no esta disponible .")

elif opcion == 2 :
    print(" conversor de palabra a numero")
    opcion_dos = input("¿ cual es la palabra que desea convertir a numero? :")
    if opcion_dos == "uno ":
        print(" el numero es " " 1 ") 
    elif opcion_dos == " dos ":
        print(" el numero es ""2")
    elif opcion_dos == " tres ":
        print(" el numero es ""3")
    elif opcion_dos == "cuatro":
        print(" el numero es ""4")
    else :
        print(" el numero seleccionado no esta registrado .")


else :
    print(" opcion no disponible")
print(" fin.")

    

