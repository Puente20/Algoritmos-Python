vmaxi=0
varchi=open('juegoba.txt','r')
vregistro=varchi.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vdepo=vector[3]
    vedad=int(vector[4])
    vsexo=vector[5]
    vcontrol=vdepo
    cp=0
    ch=0
    cm=0
    acuedadm=0
    acuedadh=0
    vproem=0
    vproeh=0
    while vregistro!='' and vcontrol==vdepo:
        cp+=1
        if vsexo=='H':
            ch+=1
            acuedadh=acuedadh+vedad
        else:
            cm+=1
            acuedadm=acuedadm+vedad
        if cp>vmaxi:
            vmaxi=cp
            vauxidepo=vcontrol
        vregistro=varchi.readline().rstrip()
        if vregistro!='':
            vector=vregistro.split(';')
            vdepo=vector[3]
            vedad=int(vector[4])
            vsexo=vector[5]
    if cm!=0:
        vproem=acuedadm/cm
    if ch!=0:
        vproeh=acuedadh/ch
    print('El deporte:',vcontrol,'lo pratican',cp,'personas')
    print('El deporte:',vcontrol,'lo pratican',cm,'mujeres')
    print('El promedio de edad de las mujeres que practican',vcontrol,'es',vproem)
    print('El promedio de edad de los hombres que practican',vcontrol,'es',vproeh)
print('Deporte que lo practican la mayor cantidad de personas:',vauxidepo)
varchi.close()
            
        
        
        