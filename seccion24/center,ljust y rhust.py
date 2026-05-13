### es posible alinear el texto qye imprimimos en pantalla de acuerdo a nuestras necesidades es decir que podemos alinear una impresion en pantalla ala izquierda
# o ala derecha o al centro
"""METODO CENTER()"""
# NOS PERMITE CENTRAR UN STRING AÑADIENDO ESPACIOS O CARACTERS SEGUND NOSTROS LO INDIQUEMOS TANTO AL INICIO Y AL FINAL
#DEL STRING PARA POSTERIORMENTE MOSTRARNOS EL MISMO STRING PERO CON LOS CAMBIOS REALIZADOS


nombre_variable= " Nando "
nombre_variable.center(10)# siempre ser numero enteror   siempre debera ser mayor ala longitud de tu variable , siempre debera ser un caracter

variable = "menu"
variable.center(10)


"""Metodo ljust"""
#nos permite alinear un String ala izquierda añadiendo espacioes o caracteres segun nosotros lo indiquemos unicamente al final del String para posteriormente mostrarnos el mismo String pero con los cambios realizados


"""""""nombre_variable.ljust()"""""" # siempre ser entero y mayor lgitud de nuestra variable
variable="menu"
variable.ljust(10)


""""Metodo rjust"""""
# nos permite alinear un String ala derecha añadiendo espacios o caracteres segund nostros lo indiquemos unicamente al inicio del String para posteriormente mostrarnos el mismo String pero con los cambios realizados

variable="menu"
variable.rjust(10)


"" "ejemplo"""
Bariable = "menu"
print(Bariable.center(6,"="))
print(Bariable.ljust(6,"="))
print(Bariable.rjust(6))
Bariable=Bariable.center(6,"=")
print(Bariable)