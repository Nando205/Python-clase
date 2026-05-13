## sentencia condicional compuestas
## else = si no


numero = 5
if numero == 5 :
    print(" el numero es cinco")
else :
    print(" el numero no es cinco ")
print(" fin ")

print(" Calcular promedio de notas")
matematica = int (input(" ingrese nota de matematicas "))
biologia = int(input(" ingrese nota de biologia "))
quimica = int(input(" ingrese nota de quimica"))

promedio = (matematica+biologia+quimica)/ 3

if promedio >= 11:
    print(" ustes aprobo")
else :
    print( " no aprobo")
print(" fin ")