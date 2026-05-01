elementos=26
canti=[0]*elementos
acu=[0]*elementos
votro=''
while votro!='N':
    vnro=int(input('Ingrese número de micro:'))
    vfecha=input('Ingrese fecha(dd/mm/aaaa):')
    vpasa=int(input('Ingrese cantidad de personas:'))
    canti[vnro]=canti[vnro]+1
    acu[vnro]=acu[vnro]+vpasa
    votro=input('¿Desea continuar?')
for e in range(1,26):
    print('El micro',e,'realizó',canti[e],'viaje/viajes')
    print('El micro',e,'transportó',acu[e],'pasajero/pasajeros')
emax=1
for e in range(1,26):
    if canti[e]>canti[emax]:
        emax=e
for e in range(1,26):
    if canti[e]==canti[emax]:
        print('El micro',e,'realizó la mayor cantidad de viajes')