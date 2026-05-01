elementos=5
vap=['']*elementos
vn=['']*elementos
ve=[0]*elementos
vpeso=[0.0]*elementos
for e in range(1,elementos):
    vap[e]=input('Ingrese apellido:')
    vn[e]=input('Ingrese nombre:')
    ve[e]=int(input('Ingrese edad:'))
    vpeso[e]=float(input('Ingrese peso:'))
emax=1
for e in range(1,elementos):
    if ve[e]>ve[emax]:
        emax=e
for e in range(1,elementos):
    if ve[e]==ve[emax]:
        print('Apellido del deportista de mayor edad:',vap[e])
        print('Nombre del deportista de mayor edad:',vn[e])
acup=0
cp=0
for e in range(1,elementos):
    acup=acup+vpeso[e]
    cp+=1
pprom=acup/cp
for e in range(1,elementos):
    if vpeso[e]<pprom:
        print('Apellido de deportista con peso menor al promedio:',vap[e])
        print('Nombre de deportista con peso menor al promedio:',vn[e])
        print('Edad de deportista con peso menor al promedio:',ve[e])

    
    
    
    
