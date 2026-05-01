vmayormassa=-1
vmayormilei=-1
varchi=open('elecciones.txt','r')
vregistro=varchi.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vciudad=vector[0]
    vmilei=int(vector[1])
    vmassa=int(vector[2])
    vcontrol=vciudad
    acumilei=0
    acumassa=0
    while vregistro!='' and vcontrol==vciudad:
        acumilei=acumilei+vmilei
        acumassa=acumassa+vmassa
        if acumilei>vmayormilei:
            vmayormilei=acumilei
            vciudadmax=vcontrol
        if acumassa>vmayormassa:
            vmayormassa=acumassa
            vciudadmaxi=vcontrol
        vregistro=varchi.readline().rstrip()
        if vregistro!='':
            vector=vregistro.split(';')
            vciudad=vector[0]
            vmilei=int(vector[1])
            vmassa=int(vector[2])
    print('Ciudad:',vcontrol,'Votos por massa:',acumassa,'Votos por milei:',acumilei)
print('Ciudad con el mayor total de votos por milei:',vciudadmax)
print('Ciudad con el mayor total de votos por massa:',vciudadmaxi)
varchi.close()