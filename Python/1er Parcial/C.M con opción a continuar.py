vopcion=''
cp=ch=cm=0
acuedad=0
while vopcion!='N':
    vap=input('Ingrese apellido:')
    vedad=int(input('Ingrese edad:'))
    vsexo=input('Ingrese sexo(H/M):')
    cp+=1
    if vsexo=='H':
        ch=+1
    else:
        cm=+1
    acuedad=acuedad+vedad
    vopcion=input('¿Desea continuar?:')
if cp!=0:
    vpro=acuedad/cp
else:
    vpro=0
print('Cantidad de personas:',cp)
print('Cantidad de hombres:',ch)
print('Cantidad de mujeres:',cm)
print('Promedio de edad:',vpro)