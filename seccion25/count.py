String = "mi mama me mima"
Contador= 0
print(String.center(20,"="))

Contador= String.count("M")
print(f"\n la letra M se encontro {Contador} veces en la cadena :{String}")

Contador= String.count("m")
print(f"\n la letra m se encontro {Contador} veces en la cadena :{String}")

Contador= String.count("mama")
print(f"\n la palabra mama se encontro {Contador} veces en la cadena :{String}")

Contador= String.count("me mima")
print(f"\n la oracion me mima se encontro {Contador} veces en la cadena :{String}")

Contador= String.count("ma")
print(f"\n la palabra ma se encontro {Contador} veces en la cadena :{String}")

Contador= String.count("m",13)
print(f"\n la letra m se encontro {Contador} veces , desde la posicion 13 en la cadena :{String}")

Contador= String.count("m",100)
print(f"\n la letra m se encontro {Contador} veces , desde la posicion 100 en la cadena :{String}")

Contador= String.count("m",-3)
print(f"\n la letra m se encontro {Contador} veces , desde la posicion -3 en la cadena :{String}")

Contador= String.count("m",3,7)
print(f"\n la letra m se encontro {Contador} veces , desde la posicion 3 hasta 7 en la cadena :{String}")

Contador= String.count("m",100,100)
print(f"\n la letra m se encontro {Contador} veces , desde la posicion 100 hasta 100 en la cadena :{String}")

Contador= String.count("m",-4,-1)
print(f"\n la letra m se encontro {Contador} veces , desde la posicion -4 hasta -1 en la cadena :{String}")


##Cuando pusiste count("m", 100), Python no lanza un error (no se rompe el programa), simplemente te devuelve 0. Esto es genial porque evita que tu aplicación se cierre si calculas mal un índice



#El método .count() es básicamente un rastreador. Su único trabajo es decirte cuántas veces aparece un "pedazo" de texto dentro de otro.