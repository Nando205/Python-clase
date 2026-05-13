## las cadenass de caracteres o mejor conocidas como string , es una serie de caracters compuestas
## como String , es una serie de caracteres compuestas por letras , numeros , signos
### y  simbolos 

## EN PYTHON EXISTEN DISTINTAS OPERACIONES PARA MANIUPILAS UNA CADA DE CARACTERES
###(STRINGS) DENTRO DE LAS CUALES SE ENCUENTRA

# LA ASIGNACION = CONSISTE EN ASIGNAAR UNA CADENA DE CARACTERES A OTRA
mensaje = " hola"
mensaje += " " ## va a sumar contenido de esta variable sin borrar lo que este dentro de ella

mensaje += " Nando" 

print(mensaje)

# LA CONCATENACION = ES UNA OPERACION QUE CONSISTE EN UNID DOS
# CADENAS O MAS PARA FORMAR UNA CADENA DE MAYOR TAMAÑO
## PARA LO CUAL ES NECESARIO UTILIZAR EL OPERADOR + 
mensaje = "Hola"
espacio = " "
nombre = " Nando"
print(mensaje + espacio + nombre)


# LA BUSQUEDA = CONSISTE EN LOCALIZAR DENTRO DE UN CADENA , UNA SUBCADENA MAS PEQUEÑA A UN CARACTER
## PARA LO CUAL ES NECESARIO UTILIZAR EL METODO FIND
mensaje = "Hola Nando"
buscar_subcadena = mensaje.find("Nando")
print(buscar_subcadena)

# LA EXTRACCION = Se trata de sacar fuera de una cadena una porcion
## de la misma segund su posicion dentro de ella
## para ellos es necesario indicar la posicion a extrar []
mensaje = "Hola Nando"
extraer_subcadena = mensaje [1:8]
print(extraer_subcadena)

# LA COMPARACION == se utiliza para comprar dos cadenas de caracteres
## para ello c utiliza el operador ==
mensaje_uno = "Hola"
mensaje_dos = "Hola "
mensaje_uno == mensaje_dos



