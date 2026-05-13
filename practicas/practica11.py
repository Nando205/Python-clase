##CONDICIONAL COMPUESTA :
## IF       :
## INSTRUCCION
##ELSE :##
## INSTRUCCION  

print (" Dime tus notas ")
nombre = input (" dime tu nombre ")
matematica = float (input ( "dime tu nota "))
Quimica =  float (input ( "dime tu nota "))
Biologia =  float (input ( "dime tu nota "))
promedio = (matematica + Quimica + Biologia) /3

if promedio >= 11 :
    print( "aprobo"+ nombre  + "  " "con un promedio ", promedio)
    print( "aprobo"+ nombre  + "  " "con un promedio ", round(promedio,4)) ## para decidir cuantas decimales c muestran 

else :
    print (" no aprobo " " con un promedio " , promedio )
    print (" no aprobo " " con un promedio " , round (promedio, 2 ))
print ( " GRACIAS ")
