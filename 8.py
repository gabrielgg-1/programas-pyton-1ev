def devuelve_dia(fecha):
    dia="" #una cadena donde vamos a construir numero a numero eldia
    cont=0
    longitud=len(fecha)
    while(cont<longitud):
        if(fecha[cont]!=" "):#detectamos si el caracter es o no un espacio
            dia=dia+fecha[cont]
            cont=cont+1
        else:
            cont=longitud
    return(dia)

def devuelve_mes(fecha):
    mes=""
    cont=0
    nespacios=0
    longitud=len(fecha)
    while(cont<longitud):
        if(fecha[cont]==" "):
            nespacios=nespacios+1
        else:
            if(nespacios==2):
                mes=mes+fecha[cont]
        cont=cont+1
    return(mes)  


def fecha():
    #Tiene que leer una fecha (en el formato adecuado)
    fecha=raw_input("Introduce la fecha en el formato: 4 de enero de 2026 ")
    dia=devuelve_dia(fecha)
    mes=devuelve_mes(fecha)
    #anio=devuelve_anio(fecha)
    print(dia)
    print(mes)
   
   
fecha()
