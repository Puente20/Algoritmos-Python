def separador(pcadena):
    vector=['']*4
    vlargo=len(pcadena)
    x=0
    e=0
    while x<vlargo:
        if pcadena[x]=='#':
            e+=1
        else:
            vector[e]=vector[e]+pcadena[x]
        x+=1
    #Pasar de cadena a variable numérica
    vector[1]=int(vector[1])
    return vector[0],vector[1],vector[2],vector[3]
#PRG PPAL
cadena=input('Ingrese cadena:')
v=separador(cadena)
print(v)