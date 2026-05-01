def fbinaria(pvector,pdatobuscar):
    vprimero=1
    vultimo=5
    vseñal=0
    while vseñal==0 and pdatobuscar>=pvector[vprimero] and pdatobuscar<=pvector[vultimo]:
        vcentral=(vprimero+vultimo)//2
        if pvector[vcentral]==pdatobuscar:
            vnroele=vcentral
            vseñal=1
        else:
            if pdatobuscar>pvector[vcentral]:
                vprimero=vcentral+1
            else:
                vultimo=vcentral-1
    if vseñal==0:
        vnroele=-1
    return vnroele
#PRG PPAL
elementos=6
legajo=[0]*elementos
apellido=['']*elementos
edad=[0]*elementos
for e in range(1,elementos):
    legajo[e]=int(input('Ingrese legajo:'))
    apellido[e]=input('Ingrese apellido:')
    edad[e]=int(input('Ingrese edad:'))
vdatobuscar=int(input('Ingrese legajo que desee buscar:'))
vnro=fbinaria(legajo,vdatobuscar)
if vnro==-1:
    print('Legajo incorrecto')
else:
    print('Legajo solicitado:',legajo[vnro])
    print('Apellido del legajo solicitado:',apellido[vnro])
    print('Edad del legajo solicitado:',edad[vnro])
    
    