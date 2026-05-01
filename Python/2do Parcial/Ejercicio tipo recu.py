def mnropalabras(pvector):
    vcp=[0]*10
    for c in range(0,10):
        vauxifra=pvector[c]
        vlargo=len(vauxifra)
        cp=0
        for x in range(0,vlargo):
            if vauxifra[x]=='#':
                cp+=1
        cp+=1
        vcp[c]=cp
    cpmax=1
    for c in range(0,10):
        if vcp[c]>vcp[cpmax]:
            cpmax=c
    print(vcp)
    print('Número de elementos con mas palabras:',cpmax)
    return
#PRG PPAL
v=[0]*10
for c in range(0,10):
    vfrase=input('Ingrese frase:')
    v[c]=vfrase
mnropalabras(v)