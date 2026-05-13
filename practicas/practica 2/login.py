clave_sucia = input("Crea tu clave de acceso: ")

# 1. Limpieza total (Quitamos espacios accidentales)
clave = clave_sucia.strip()

# 2. ¿Empieza con número? (Slicing posición 0)
# Usamos un if para evitar error si la clave está vacía
if len(clave) > 0:
    empieza_con_numero = clave[0].isdigit()
    
    # 3. ¿Termina con signo #? (Slicing posición final)
    termina_con_hash = clave.endswith("#")
    
    # 4. Verificación final (Ambas deben ser True)
    es_valida = empieza_con_numero and termina_con_hash
else:
    es_valida = False

# --- RESULTADO ---
print(f"\nClave procesada: '{clave}'")
print(f"¿La clave cumple con los requisitos?: {es_valida}")