def indexada(pvector,pdatobuscar):
    vbandera=0
    vnroh=-1
    x=0
    while x<len(pvector) and vbandera==0:
        if pdatobuscar>=pvector[x]:
            if pdatobuscar==pvector[x]:
                vnroh=x
                vbandera=1
        else:
            vbandera=1
        x+=1
    return vnroh
elementos=3
legajo=[0]*elementos
apellido=['']*elementos
edad=[0]*elementos
for e in range(0,elementos):
    legajo[e]=int(input('Ingrese legajo:'))
    apellido[e]=input('Ingrese apellido:')
    edad[e]=int(input('Ingrese edad:'))
vdatobuscar=int(input('Ingrese legajo que desee buscar:'))
vnro=indexada(legajo,vdatobuscar)
if vnro==-1:
    print('Legajo incorrecto')
else:
    print('Legajo solicitado:',legajo[vnro])
    print('Apellido del legajo solicitado:',apellido[vnro])
    print('Edad del legajo solicitado:',edad[vnro])