vauxiv=-1
vauximp=-1
varchi=open('ventas_autos.txt','r')
vregistro=varchi.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vcod=int(vector[1])
    vimp=float(vector[2])
    vcontrol=vcod
    cv=0
    acui=0
    while vregistro!='' and vcontrol==vcod:
        cv+=1
        acui=acui+vimp
        vregistro=varchi.readline().rstrip()
        if vregistro!='':
            vector=vregistro.split(';')
            vcod=int(vector[1])
            vimp=float(vector[2])
    if cv>vauxiv:
        vauxiv=cv
        cmayor=vcontrol
    if acui>vauximp:
        vauximp=acui
        cmayori=vcontrol
    print('Código de vendedor:',vcontrol)
    print('Cantidad de ventas realizadas:',cv)
    print('Total de importe facturado:',acui)
print('Código de vendedor con la mayor cantidad de ventas realizadas:',cmayor)
print('Código de vendedor con el mayor total de importe facturado:',cmayori)
            