### operadores Logicos
## CONJUNCION AND ( que cambas condiciones se deben cumplir)
## Disyuncion or ( es identificar que una de las dos condiciones se cumplan)
## Negacion not( negar la condicion)

## EJEMPLO

numero_uno = int(input(" ingrese numnero"))
if numero_uno == 5 and  numero_uno >= 5 :
    print(" ambos cumplen")
else :
    print(" ninguno cumple")


### or
numero_uno = int(input(" ingrese numnero"))
numero_dos = int(input(" ingrese numero"))
if numero_uno == 5 or  numero_dos >= 5 :
    print(" ambos cumplen")
else :
    print(" ninguno cumple")


### not
numero_dos = int(input(" ingrese numnero"))
if  not numero_dos > 5 :
    print("la condicion se invirtio y se cumple al ser un numero menor o igual a 5")
else :
    print(" ninguno cumple")
