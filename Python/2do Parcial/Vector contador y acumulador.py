elementos=3
vectorc=[0]*elementos
vectora=[0.0]*elementos
votro=''
while votro!='N':
    vcodven=int(input('Ingrese código de vendedor(1-20):'))
    vauto=input('Marca de auto:')
    vimpfactu=float(input('Ingrese importe facturado:'))
    vectorc[vcodven]+=1
    vectora[vcodven]=vectora[vcodven]+vimpfactu
    votro=input('¿Desea continuar?:')
emax=1
for e in range(1,elementos):
    print('El vendedor',e,'realizo',vectorc[e],'ventas')
    print('El vendedor',e,'facturó',vectora[e])
    if vectorc[e]>vectorc[emax]:
        emax=e
for e in range(1,elementos):
    if vectorc[e]==vectorc[emax]:
        print('Código de vendedor con mas ventas',e)
    