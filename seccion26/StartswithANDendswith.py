String= "Diana de peina sola"
resultado= 0
stars_with="Ejemplos con startswith()"
ends_with="Ejemplos con endswith()"

print(f"\n{stars_with.rjust(50,'=')}\n")

resultado=String.startswith("D")
print(f"\n{String} empieza con la subcadena 'D': {resultado}")

resultado=String.startswith("d")
print(f"\n{String} empieza con la subcadena 'd': {resultado}")

resultado=String.startswith("Diana")
print(f"\n{String} empieza con la subcadena 'Diana': {resultado}")

resultado=String.startswith("diana")
print(f"\n{String} empieza con la subcadena 'diana': {resultado}")

resultado=String.startswith("se",6)
print(f"\n{String} empieza con la subcadena se, desde la posicion 6: {resultado}")

resultado=String.startswith("se",6,7)
print(f"\n{String} empieza con la subcadena se, desde la posicion 6, hasta la 7: {resultado}")

resultado=String.startswith("se",100,100)
print(f"\n{String} empieza con la subcadena se, desde la posicion 100, hasta la 100: {resultado}")

resultado=String.startswith("se",-4,-1)
print(f"\n{String} empieza con la subcadena se, desde la posicion -4, hasta la -1 {resultado}")




print(f"\n{ends_with.rjust(50,'=')}\n")

resultado=String.endswith("A")
print(f"\n{String} termina con la subcadena 'A': {resultado}")

resultado=String.endswith("a")
print(f"\n{String} termina con la subcadena 'a': {resultado}")

resultado=String.endswith("sola")
print(f"\n{String} termina con la subcadena 'sola ': {resultado}")

resultado=String.endswith("sola", 10)
print(f"\n{String} termina con la subcadena 'sola', desde la posicion 10: {resultado}")

resultado=String.endswith("s", 9,14)
print(f"\n{String} termina con la subcadena 's', desde la posicion 9 hasta la 14: {resultado}")

resultado=String.endswith("s", 100,100)
print(f"\n{String} termina con la subcadena 's', desde la posicion 100 hasta la 100: {resultado}")

resultado=String.endswith("s", -4,-2)
print(f"\n{String} termina con la subcadena 's', desde la posicion -4 hasta la -2: {resultado}")




##String.endswith("s", -4, -2) es una jugada de nivel avanzado. Estás mirando el final de la cadena de forma relativa. Esto es súper útil cuando no sabes qué tan largo es el nombre de un producto pero sabes que el código importante está al final.
##En tu ejemplo String.startswith("se", 6, 7), te da False. ¿Por qué? Porque "se" tiene dos letras, y tú le estás dando un espacio de solo una posición (de la 6 a la 7). Es como intentar meter un carro en un garaje donde solo cabe una moto.
##Como viste, si buscas en la posición 100 de una frase corta, Python no explota, simplemente te dice False. Esto es seguridad pura para tu programa.




