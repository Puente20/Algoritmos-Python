elementos=21
canti=[0]*elementos
total=[0]*elementos
votro=''
while votro!='N':
    vnro=int(input('Ingrese número de micro:'))
    vdestino=input('Ingrese destino:')
    vfecha=input('Ingrese fecha(dd/mm/aaaa):')
    vpasa=int(input('Ingrese cantidad de pasajeros:'))
    canti[vnro]+=1
    total[vnro]=total[vnro]+vpasa
    votro=input('¿Desea continuar?:')
for c in range(1,elementos): #No existe el micro 0
    print('El micro número',c,'realizo',canti[c],'viaje/viajes')    
    print('El micro número',c,'transportó',total[c],'pasajero/pasajeros')   
cmax=1
cmin=1
for c in range(1,elementos):
    if canti[c]>canti[cmax]:
        cmax=c 
    if canti[c]<canti[cmin]:
        cmin=c
for c in range(1,elementos):
    if canti[c]==canti[cmax]:
        print('Número de micro con la mayor cantidad de viajes realizados',c)
    if canti[c]==canti[cmin]:
        print('Número de micro con la menor cantidad de viajes realizados',c)
        