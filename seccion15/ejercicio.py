print(" caja registradora ")
total = 0
precio = float(input(" ingrese el precui del producto "))

while precio > 0 :
    total+= precio
    precio=float(input(" ingrese el precio del producto "))
print( "-" * 30 )

if total>100 :
    descuento = total * 0.10 
    total_final = total - descuento
    print(" el subtotal es " , total)
    print(" felicidades se aplico un descuento del 10 % ")
    print(" total a pagar " , total_final)
else :
    print(" total a pagar ", total)
print(" ----Graciass por usar el sistema ")

