## islowe lower isupper y upper 

# contamos con metodos para identificar si una cadena de caracteres se encuentra completamente
# en mayusculas o miniculas 


"Metodos islower y lower"
# se utilizan para identificar si todas las letras de una cadena de caracteres se encuentran en minisculas
# y de no ser asi converitr todas las letras en minisculas

"nombre_variable.islower()"
"nombre_variable.lower()"

variable="Nando bit"
variable.islower() ## retorna un balor booleano true  o falso
variable.lower()
print(variable)

"Metodos isupper y upper"
#Se utiliza para identificar si todas las letras de una cadena de caracteres se encuentras en mayusculas y de no ser asi converitr
# todas las letras en mayusculas

# supongamos que tenemos un String con algunas minusculas 
variable= " Nando bit"
variable.isupper() # true o false
variable.upper()
print(variable)


"Ejemplo"
ejecutor ="Nando Bit"
print(ejecutor.islower())
ejecutor= ejecutor.lower()
print(ejecutor)
print(ejecutor.isupper())
print(ejecutor.upper())
print(ejecutor)