bateria = 20

while bateria <= 100:
    if bateria == 80:
        print("¡Alerta! Carga detenida al 80% por seguridad.")
        break
        __________  # 1. ¿Qué palabra detiene el bucle por completo?
        
    print(f"Cargando... {bateria}%")
    bateria +=10

    