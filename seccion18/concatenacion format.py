##  la concatenacion es una operacion que consister en la union de dos o mas cadenas
# DE CARACTERES MEJOR CONOCOCIDOS COMO STRINGS
# es importante mencionar que la concatenacion puede llevarse a cabo uniendo dos cadenas de caracteres o bien enlazando un unico
# caracter de otra cadena de caracteres

# una de estas alternativas es utulizar el metodo FORMAT()
# el metodo format nos permite mostrar los valores contenidos es una variable y utilizarlos dentro de una cadena
# de caracteres , sustituyendo el nobre de la varaible con un juego de {} ubicandolos en la posicion donde queremos
# que se muesren dichos valores 

# algo importante de mencionar es que cuando utilizamos el metodo format la concatenacion se puede realizar 
# sin importar que las variables sea nde tipo String o de tipo numerico

" hola carlos tienes 22 años"
nombre ="Carlos "
años = 22 
print(" hola {nombre} tienes {años}.".format(nombre="Carlos",años=22))