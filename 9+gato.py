# -*- coding: cp1252 -*-
def muestra_menu():
    print("**********************************************************")
    print("*                        M E N U                         *")
    print("**********************************************************")
    print("      |\      _,,,---,,")
    print("ZZZzz /,`.-'`'    -.  ;-;;,_")
    print("     |,4-  ) )-,_. ,\ (  `'-'")
    print("    '---''(_/--'  `-'\_)  ")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    opcion=input("ELIJA UNA OPCION (1-4): ")
    return(opcion)

def devuelve_suma(n1,n2):
    suma=n1+n2
    return(suma)

def devuelve_resta(n1,n2):
    resta=n1-n2
    return(resta)

def devuelve_multiplicacion(n1,n2):
    multiplicacion=n1*n2
    return(multiplicacion)

def devuelve_division(n1,n2):
    division=float(n1)/n2
    return(division)

def calculadora():
    #Lee dos numeros
    repetir=True
    while(repetir):
        n1=input("Introduce un numero: ")
        n2=input("Introduce otro numero: ")
        respuesta=0
        #muestra el menú y lee la opcion
        opcion=muestra_menu()
        if(n2==0 and opcion==4):
            print("ERROR: vas a dividir para cero. Elige otros dos numeros.")
        else:
            repetir=False
    #invoca la funcion que hace lo que le hemos pedido
    if(opcion==1):
        respuesta=devuelve_suma(n1,n2)
    if(opcion==2):
        respuesta=devuelve_resta(n1,n2)
    if(opcion==3):
        respuesta=devuelve_multiplicacion(n1,n2)
    if(opcion==4):
        respuesta=devuelve_division(n1,n2)
    print("SOLUCION: "+str(respuesta))
calculadora()
