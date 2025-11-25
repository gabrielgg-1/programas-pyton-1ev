# -*- coding: cp1252 -*-
def Suma():
    cadena=raw_input("Dime tu nombre: ")#Lee cadena como una cadena de caracteres
    print("Bienvenido "+ cadena)
    num1=input("Dime un numero: ")# Lee num1 como número
    num2=input("Dime otro numero: ")#Lee num2 como número
    print(str(num1)+" + "+str(num2)+" = "+ str(num1+num2))# str() convierte un número en una cadena

Suma()
