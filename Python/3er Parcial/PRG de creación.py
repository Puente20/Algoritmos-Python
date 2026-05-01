varchivosocio=open('socios.txt','w')
votro=''
while votro!='N':
    vnrosocio=int(input('Número socio:'))
    vapel=input('Apellido:')
    valtu=float(input('Altura:'))
    vedad=int(input('Edad:'))
    vdepor=input('b:basquet,v:voley,f:futbol:')
    vregistro=str(vnrosocio)+';'+vapel+';'+str(valtu)+';'+str(vedad)+';'+vdepor
    varchivosocio.write(vregistro)
    varchivosocio.write('\n')
    votro=input('¿Desea continuar?:')
varchivosocio.close()
    