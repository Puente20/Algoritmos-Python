vector=['']*5
vmaxi=-1
varchi=open('deportistas.txt','r')
vregistro=varchi.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vedad=int(vector[3])
    vsexo=vector[2]
    vdepo=vector[4]
    vcontrol=vdepo
    cp=0
    cm=0
    acum=0
    vprom=0
    while vregistro!='' and vcontrol==vdepo:
        cp+=1
        if vsexo=='M':
            cm+=1
            acum=acum+vedad
        vregistro=varchi.readline().rstrip()
        if vregistro!='':
            vector=vregistro.split(';')
            vedad=int(vector[3])
            vsexo=vector[2]
            vdepo=vector[4]
    vprom=acum/cm
    if cp>vmaxi:
        vmaxi=cp
        vauximayor=vcontrol
    print('Deporte:',vcontrol)
    print('Cantidad de personas:',cp)
    print('Promedio de edad de las mujeres:',vprom)
print('Deporte que lo realizan la mayor cantidad de personas:',vauximayor)
varchi.close
            
            