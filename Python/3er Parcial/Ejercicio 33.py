vmayormilei=-1
vmayormassa=-1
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
        vregistro=varchi.readline().rstrip()
        if vregistro!='':
            vector=vregistro.split(';')
            vciudad=vector[0]
            vmilei=int(vector[1])
            vmassa=int(vector[2])
    if acumilei>vmayormilei:
        vmayormilei=acumilei
        vcmileiauxi=vcontrol
    if acumassa>vmayormassa:
        vmayormassa=acumassa
        vcmassaauxi=vcontrol
    print('Ciudad:',vcontrol)
    print('Votos por Milei:',acumilei)
    print('Votos por Massa:',acumassa)
print('Ciudad con el mayor total de votos por Milei:',vcmileiauxi)
print('Ciudad con el mayor toal de votos por Massa:',vcmassaauxi)
varchi.close()
        
        
            
        