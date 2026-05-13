## los bucles o ciclos puede nser interrumpidos ,o simplemente,dejar de 
#ejecutar el codigo que se encuentre edentro del bucle e iniciar una 
#nueva iteracion

# sentencias break y continue
# una iteracion es la repeticion de un segmento de codigo
# dentro de un programa 

"sentencia break"
# se utiliza para detener la ejecucion de una iteracion y salir de ella
# con lo cual , el programa podra continuar con la ejecucion del codigo que se
# encuentre fuera de nuestro bucle

""" ejemplo"""
print(" while con la sentencia break")
contador = 0
while contador  < 10:
    contador +=1

    if contador == 5 :
        break
    print(" valor actual de la variable :", contador)
print(" fin del programa , la sentencia break se ha ejecutado .")

"sentencia continue"
#la cual permite detener la iteracion actual y volver al principio del bucle
# para realizar nueva iteracion , si es que la condicion
# que rige a nuestro bucle se sigue  cumpliendo 


print(" while con la sentencia continue")
contador = 0
while contador  < 10:
    contador +=1

    if contador == 5 :
        continue
    print(" valor actual de la variable :", contador)
print(" fin del programa , la sentencia continue se ha ejecutado .")


x = 5
x += 10
x *=2
x //=4
x%=3
print(x)


stock = [5,0,12,-1,8]
total = 0
i = 0

while i < 5 :
    valor = stock[i]
    i+=1
    if valor == 0 :
        continue
    if valor < 0 :
        break
    total+=valor
print(" total de productos :", total)
