print(" TRABAJADORES ")
departamento = int(input(" ingrese el departamento en el que esta"))
año = float(input("ingrese el año del servicio"))
if departamento == 1:
    if año >= 1  and año < 2: 
     print(" recibiste 6 dias de vacaciones")
    elif año >= 2 and año <= 6 :
       print(" tiene derecho a 14 dias de vacaciones")  
    elif año >=7 :
       print("tiene derecho a 20 dias de vacaciones")
    else :
       print(" no tiene derechos a vacaciones")     

    
elif  departamento == 2 :
    if año >= 1  and año < 2: 
     print(" recibiste 7 dias de vacaciones")
    elif año >= 2 and año <= 6 :
       print(" tiene derecho a 15 dias de vacaciones")  
    elif año >=7 :
       print("tiene derecho a 22 dias de vacaciones")
    else :
       print(" no tiene derechos a vacaciones")     

elif departamento == 3 :
    if año >= 1  and año < 2: 
     print(" recibiste 10 dias de vacaciones")
    elif año >= 2 and año <= 6 :
       print(" tiene derecho a 20 dias de vacaciones")  
    elif año >=7 :
       print("tiene derecho a 30 dias de vacaciones")
    else :
       print(" no tiene derechos a vacaciones")     

         