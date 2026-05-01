elementos=4
vnro=[0]*elementos
vap=['']*elementos
vedad=[0]*elementos
for c in range(1,elementos):
    vnro[c]=int(input('Ingrese número de socio:'))
    vap[c]=input('Ingrese apellido:')
    vedad[c]=int(input('Ingrese edad:'))
cmin=1
for c in range(1,elementos):
    if vedad[c]<vedad[cmin]:
        cmin=c
for c in range(1,elementos):
    if vedad[c]==vedad[cmin]:
        print('Número de socio de persona con menor edad:',vnro[c])
        print('Apellido de persona con menor edad:',vap[c])
    