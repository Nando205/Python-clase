## ejercicio 1
print(" tiempo trabajado")
nombre = str(input(" ingrese  su nombre"))
clave = int(input(" ingrese su clave 1 , 2 ,3"))
año_trabajado = int(input(" ingrese sus años trabajados"))

if clave == 1 :
    año_trabajado == 1 
    print(" usted tiene 6 dias de vacaciones")
elif año_trabajado == 2 and año_trabajado == 6:
    print(" usted tiene 14 dias de vacaciones")
elif año_trabajado >= 7:
    print(" usted tendra 20 dias de vacaciones ")
else : 
    print( " No tiene vacaciones")

if clave == 2 :
    año_trabajado == 1
    print("usted tiene derecho a 7 dias de vacaciones ")
elif año_trabajado == 2 and año_trabajado == 6 :
    print(" tiene 15 dias de vacaciones")
elif año_trabajado >=7 :
    print(" tiene 22 dias de vacaciones ")

if clave == 3 :
    año_trabajado == 1
    print(" tiene 10 dias de vacaciones ")
elif año_trabajado == 2 and año_trabajado == 6:
    print(" tiene 20 dias de vacaciones ")
elif año_trabajado >= 7 :
    print(" tiene 30 dias de vacaciones")
if clave > 4 :
    print(" la clave no exite")





