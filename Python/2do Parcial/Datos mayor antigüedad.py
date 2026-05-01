votro=''
vminimo=999999999
while votro!='N':
    vfecha=input('Ingrese fecha(dd/mm/aaaa):')
    vlegajo=int(input('Ingrese legajo:'))
    vanio=vfecha[6:]
    vmes=vfecha[3:5]
    vdia=vfecha[:2]
    vunion=vanio+vmes+vdia
    vfechan=int(vunion)
    if vfechan<vminimo:
        vminimo=vfechan
        vfechaauxi=vfecha
        vlegaauxi=vlegajo
    votro=input('¿Desea continuar?:')
print('Fecha de la persona de mayor antigüedad:',vfechaauxi)
print('Legajo de la persona de mayor antigüedad:',vlegaauxi)

