## sentencia condicionales simples if

print (" sistema de notas ")
nombre =  input (" dime tu nombre ")
matematicas = int ( input ("dime tu nota de matematicas "))
quimica = int (input ( " dime tu nota de quimica "))
fisica = int (input ( " dime tu nota de fisica"))

promedio = (matematicas + quimica + fisica )/3
promedio = int (promedio)
if promedio >= 12 :
    print(" felicidades  " + nombre + " aprobaste "" con un promedio de : ", promedio )
else :
    print (" no aprobo")
