vectorfrases=['']*2
vectorcp=[0]*2
for c in range(0,2):
    vfrase=input('Ingrese frase:')
    vectorfrases[c]=vfrase
print(vectorfrases)
for c in range(0,2):
    vauxifra=vectorfrases[c]
    vlargo=len(vauxifra)
    cp=0
    for x in range(0,vlargo):
        if vauxifra[x]==' ':
            cp+=1
    cp+=1
    vectorcp[c]=cp
print(vectorcp)
cpmax=0
for c in range(0,2):
    if vectorcp[c]>vectorcp[cpmax]:
        cpmax=c
for c in range(0,2):
    if vectorcp[c]==vectorcp[cpmax]:
        print('Frases con mayor cantidad de palabras:',vectorfrases[c])




