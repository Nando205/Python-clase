String= "0123456789"
substring= ""

print(f"cadena principal : {String}")

substring= String[0]
print(f"\n subcadena con el indice en la posicion 0 es  : {substring}")

substring= String[5]
print(f"\n subcadena con el indice en la posicion 5 es  : {substring}")

substring= String[-4]
print(f"\n subcadena con el indice en la posicion -4 es  : {substring}")

substring= String[0:3]
print(f"\n subcadena con el indices en la posiciones 0 hasta 3 es  : {substring}")

substring= String[:3]
print(f"\n subcadena con el indices en la posiciones  hasta 3 es  : {substring}")

substring= String[5:]
print(f"\n subcadena con el indices en la posiciones [5:0]es  : {substring}")

substring= String[-4:-1]
print(f"\n subcadena con el indices en la posiciones [-4:-1]es  : {substring}")

substring= String[:]
print(f"\n subcadena con el indices en la posiciones [:]es  : {substring}")

substring= String[1:6:2]
print(f"\n subcadena con el indices en la posiciones [1:6:2]es  : {substring}")

substring= String[::3]
print(f"\n subcadena con el indices en la posiciones [::3]es  : {substring}")


#1. El tercer parámetro: El Salto (step)
#En tus últimos dos ejemplos usaste el formato [inicio : fin : salto].

#String[1:6:2]: Empieza en 1, llega hasta el 6, pero va de 2 en 2. Por eso te sale 135.

#String[::3]: Recorre toda la cadena pero solo toma cada tercer carácter.

#🔍 2. Los Índices Negativos
#String[-4:-1] es clave. Recuerda siempre que el índice final no se incluye. Por eso, aunque el -1 es el último número (9), el slicing se detiene en el -2 (8).

