votro=''
vminimo=999999999
while votro!='N':
    vlega=int(input('Ingrese número de legajo:'))
    vsue=float(input('Ingrese sueldo:'))
    vfecha=input('Ingrese fecha(dd/mm/aaaa):')
    vanio=vfecha[6:]
    vmes=vfecha[3:5]
    vdia=vfecha[:2]
    vunion=vanio+vmes+vdia
    vfechan=int(vunion)
    if vfechan<vminimo:
        vminimo=vfechan
        vlega1=vlega
        vsue1=vsue
    votro=input('¿Desea continuar?:')
print('Legajo de la persona con mayor antigüedad:',vlega1)
print('Sueldo de la persona con mayor antigüedad:',vsue1)

    
