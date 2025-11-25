# -*- coding: cp1252 -*-
def dale_la_vuelta_a_ese_numerico():
    numero=input("Dime un numerico to guapo que le doy la vuelta y tal, antonio subeme nota en fisica porfavor: ")
    suma=0
    permanecer=True
    suma2=""
    while(permanecer==True):
        suma=numero%10
        numero=numero/10
        print(str(suma2)+str(suma))
        suma2=str(suma2)+str(suma)
        if(numero<10):
            suma=numero
            permanecer=False
    print(str(suma2)+str(suma))
    

dale_la_vuelta_a_ese_numerico()
