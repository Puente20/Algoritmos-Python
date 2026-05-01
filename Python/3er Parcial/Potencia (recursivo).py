def fpotencia(pbase,pexpo):
    if pexpo==0:
        vauxip=1
    else:
        vauxip=fpotencia(pbase,(pexpo-1))*pbase
    return vauxip
#PRG PPAL
vbase=int(input('Base:'))
vexpo=int(input('Exponente:'))
print(fpotencia(vbase,vexpo))