elementos=3
contador=[0]*elementos
acumulador=[0.0]*elementos
promedio=[0.0]*elementos
votro=''
while votro!='N':
    vnroven=int(input('Ingrese número de vendedor:'))
    vnrofactura=int(input('Ingrese número de factura:'))
    vfecha=input('Ingrese fecha(dd/mm/aaaa):')
    vimporte=float(input('Ingrese importe facturado:'))
    contador[vnroven]=contador[vnroven]+1
    acumulador[vnroven]=acumulador[vnroven]+vimporte
    votro=input('¿Desea continuar?:')
for e in range(1,elementos):
    promedio[e]=acumulador[e]/contador[e]
    print('El vendedor',e,'realizo',contador[e],'venta/ventas')
    print('El vendedor',e,'facturó',acumulador[e])
    print('El vendedor',e,'posee un promedio de importe facturado de',promedio[e])
emax=1
imax=1
for e in range(1,elementos):
    if contador[e]>contador[emax]:
        emax=e
for e in range(1,elementos):
    if contador[e]==contador[emax]:
        print('El vendedor',e,'realizo la mayor cantidad de ventas')
for i in range(1,elementos):
    if acumulador[i]>acumulador[imax]:
        imax=i
for i in range(1,elementos):
    if acumulador[i]==acumulador[imax]:
        print('El vendedor',i,'posee el mayor importe facturado')
    