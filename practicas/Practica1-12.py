print(" Calculadora ")
precio = float(input("Dime el precio del producto "))
cantidad= int (input("Dime la cantidad comprada "))
total = precio * cantidad

if total >= 100 :
    descuento = total % 15
    totalfinal = total - descuento
    print(f"¡Felicidades! Tienes un descuento de: ${descuento}")
else :
    totalfinal = total 
    print("no hay descuento ")
print(f"El total a pagar es: ${totalfinal}")