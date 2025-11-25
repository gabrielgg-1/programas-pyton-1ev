# -*- coding: cp1252 -*-
def contrasena():
    nombre=raw_input("Dime tu nombre: ")
    ape1=raw_input("primer apellido: ")
    ape2=raw_input("segundo apellido: ")
    fecha=raw_input(" Año de nacimiento (aaaa): ")
    password=nombre[0:3]+ape1[0:3]+ape2[0:3]+fecha[2:4]
    print("Contrasena: "+password)


contrasena()
