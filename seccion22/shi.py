# 1. Entrada de datos
usuario_raw = input("Introduce tu nombre de usuario: ")

# 2. Análisis y Limpieza
es_titulo =input("ingrese su titulo") # ¿Cómo preguntarías si es Título?
usuario_limpio = usuario_raw.strip()# Aplica strip y lower aquí

# 3. La Condición
if usuario_limpio == "nandobit":
    # Imprime el éxito con f-string
    print(f"") 
else:
    # Imprime el error con f-string
    print(f"")

# 4. El dato curioso
print(f"¿Escribiste con formato de título?: {es_titulo}")