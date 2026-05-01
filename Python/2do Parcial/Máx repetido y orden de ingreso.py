def cargavector():
    vectorcito=[0]*elementos
    for e in range(0,elementos):
        vn=int(input('Ingrese número:'))
        vectorcito[e]=vn
    return vectorcito
def hallarmaxi(pvector):
    emaxi=0
    for x in range(0,elementos):
        if pvector[x]>pvector[emaxi]:
            emaxi=x
    return emaxi
def mostrarorden(ve,pemaxi):
    print('Mayor:',ve[pemaxi])
    for e in range(0,elementos):
        if ve[e]==ve[pemaxi]:
            vorden=e+1
            print('Orden:',vorden)
    return
#Prg ppal
elementos=5
v=[0]*elementos
v=cargavector()
emaxi=hallarmaxi(v)
mostrarorden(v,emaxi)

    
    