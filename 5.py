# -*- coding: cp1252 -*-
def ululador():
    frase_entrada=raw_input("Dime algo coherente: ")#Leo una palabra
    frase_salida="" #Creo una cadena vacía
    vocales="aeiou"
    for cont in range(0,len(frase_entrada)):
        if(frase_entrada[cont]=='a'):#Si la letra que toca es la 'a'  ...
            frase_salida=frase_salida+'u' #...concateno una 'u'
        else:#Si no lo es...
            frase_salida=frase_salida+frase_entrada[cont] #...concateno la letra que toca
    print(frase_salida)

ululador()
