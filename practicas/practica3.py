print(" stock de mini-inventario")
articulo = str(input(" dime el articulo"))
producto= int(input(" ingrese su stock actual"))
Unidadesvendidas= int(input("ingrese cuantas unidades c vendieron "))

stock= producto - Unidadesvendidas
nuevostock = stock
if nuevostock ==0 :
    print(" Agotado")
elif nuevostock <= 5:
    print("Alerta Stock Critico")
elif nuevostock >5 :
    print(" stock saludable")
print(" final" 
"")
