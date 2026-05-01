def separador(pcadena):
    vector=['']*4
    c=0
    i=0
    vlargo=len(pcadena)
    while i<vlargo:
        if pcadena[i]==';':
            c+=1
        else:
            vector[c]=vector[c]+pcadena[i]
        i+=1
    return vector[0],vector[1],vector[2],vector[3]
#PRG PPAL
cadena=input('Ingrese cadena:')
v=separador(cadena)
print(v)
            
