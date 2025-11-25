# -*- coding: cp1252 -*-
def muestra_anteriores(numero,correlativo):
    for cont in range(1,correlativo+1):
        print(numero+cont)
def muestra_posteriores(numero,correlativo):
    for cont in range(1,correlativo+1):
        print(numero-cont)
       
#muestra_posteriores(numero,correlativo):

def devuelve_numeros():
    #pedir un número
    numero=input("Dame un numero: ")
    correlativo=input("Cuantos numeros anteriores y posteriores quieres: ")
    #mostrar por pantalla los tres números anteriores
    muestra_anteriores(numero,correlativo)
    #mostrar por pantalla los tres números posteriores
    muestra_posteriores(numero,correlativo)
   
devuelve_numeros()


#Escriba un programa que pida un número y devuelva la suma de sus dígitos.
#Por ejemplo, si introduce el 243 devuelve 9.

def suma_digitos():
    #Pedir un número y lo leo como una cadena
    numero=raw_input("Dime un número de varias cifras: ")
    longitud=len(numero)
    suma=0
    for cont in range(0,longitud):
        suma=suma+int(numero[cont])
    #trocearlo en cifras
    print(suma)
    #Sumo o acumulo las cifras en una variable acumuladora
suma_digitos()
___________________________
#de otro modo

#Escriba un programa que pida un número y devuelva la suma de sus dígitos.
#Por ejemplo, si introduce el 243 devuelve 9.

def suma_digitos_2():
    #Pedir un número y lo leo como un entero
    numero=input("Dime un número de varias cifras: ")
    suma=0
    permanecer=True#Mientras permanecer sea verdadero, el programa esta atrapado
    #en un bucle.
    while(permanecer==True):
        suma=suma+(numero%10)#suma acumula los restos
        numero=numero/10
        print("suma= "+str(suma)+"numero= "+str(numero))
        if(numero<10):
            suma=suma+numero#Sumo el último cociente
            permanecer=False
    print(suma)
   
suma_digitos_2()
