elementos=51
c=[0]*elementos
a=[0]*elementos
votro=''
while votro!='N':
    vnro=int(input('Ingrese número de máquina:'))
    vfecha=input('Ingrese fecha de producción:')
    vmprod=int(input('Ingrese metros producidos:'))
    vsec=int(input('Ingrese seccion del cable:'))
    c[vnro]=c[vnro]+1
    a[vnro]=a[vnro]+vmprod
    votro=input('¿Desea continuar?:')
for e in range(1,elementos):
    print('La máquina',e,'realizo',c[e],'producción/produciones')
    print('La máquina',e,'produjo',a[e],'metro/metros')
emax=1
for e in range(1,elementos):
    if a[e]>a[emax]:
        emax=e
for e in range(1,elementos):
    if a[e]==a[emax]:
        print('Número de máquina con la mayor cantidad de metros producidos:',e)
        