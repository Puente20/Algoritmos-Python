def f_cantiPalabras(pVectorFra):
    elementos=5
    v=[0]*elementos
    for c in range(0,elementos):
        vauxifra=pVectorFra[c]
        vlargo=len(vauxifra)
        cp=0
        for x in range(0,vlargo):
            if vauxifra[x]==' ':
                cp+=1
        cp+=1
        v[c]=cp
    return v
#PRG PPAL
elementos=5
vfra=['']*elementos
for c in range(0,elementos):
    vfra[c]=input('Ingrse frase:')
vcp=f_cantiPalabras(vfra)
print(vcp)
