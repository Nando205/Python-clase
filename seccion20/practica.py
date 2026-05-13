NombreProducto=input(" ingrese nombre del producto")
Precio_Unitario= float(input(" ingrese precio del producto"))
Cantidad_Comprada= int(input(" ingrese la cantidad  comprada")) 

total=Precio_Unitario*Cantidad_Comprada
if total >100 :
    descuento = total + 0.10
    total_final=total-descuento
    print("si tiene descuento es :{descuento}")
else :
    total_final=total
    print(" no hay descuento")
print(" el ticket es {NombreProducto} el precio es {Precio_Unitario}y la cantidad es {Cantidad_Comprada}y el total es {PrecioUnitario * CantidadComprada}")