def secuencial(pvector,pdatobuscar):
    x=0
    vbandera=0
    while vbandera==0 and x<len(pvector):
        if pvector[x]==pdatobuscar:
            vnroh=x
            vbandera=1
        x+=1
    if vbandera==0:
        vnroh=-1
    return vnroh
#Prg ejemplo
elementos=3
legajo=[0]*elementos
apellido=['']*elementos
edad=[0]*elementos
for e in range(0,elementos):
    legajo[e]=int(input('Ingrese legajo:'))
    apellido[e]=input('Ingrese apellido:')
    edad[e]=int(input('Ingrese edad:'))
vdatobuscar=int(input('Ingrese legajo que desee buscar:'))
vnro=secuencial(legajo,vdatobuscar)
if vnro==-1:
    print('Legajo incorrecto')
else:
    print('Legajo solicitado:',legajo[vnro])
    print('Apellido del legajo solicitado:',apellido[vnro])
    print('Edad del legajo solicitado:',edad[vnro])
    