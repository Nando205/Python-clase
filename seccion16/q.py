x = 20
while x > 5:
    x-= 5
    if x == 10 :
        break
    print(x)
print("fin")

pagos = [100, 0, 200, -50, 300]
total = 0
i = 0

while i < 5:
    pago = pagos[i]
    i += 1 

    if pago ==0 :
        continue
    if pago < 0 :
        break
    total = pago + total
    
    # --- TU CÓDIGO AQUÍ ---
    # Si pago es 0, salta
    # Si pago es menor a 0, rompe
    # Sumar el pago al total
    
print("Total procesado:", total)

ventas = [20, 0, 30, 150, 40]
caja = 50
i = 0

while i < 5:
    ticket = ventas[i]
    i += 1
    
    # 1. Si el ticket es 0, "pasa de largo" (rebelde)
    if ticket == 0:
        continue
        __________  # Escribe la palabra aquí
        
    # 2. Si el ticket es mayor a 100, "rompe" el bucle
    if ticket > 100:
        break
    
        __________  # Escribe la palabra aquí
        
    # 3. Sumar el ticket a la caja
    caja += ticket

print("Dinero final en caja: $", caja)


    