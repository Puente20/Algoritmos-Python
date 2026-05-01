cantit=[0]*13
acut=[0.0]*13
cantip=[0]*13
acup=[0.0]*13
vpromt=[0.0]*13
vpromp=[0.0]*13
votro=''
while votro!='N':
    vfecha=input('Ingrese fecha(dd/mm/aaaa):')
    vtemp=float(input('Ingrese temperatura:'))
    vpre=float(input('Ingrese presión:'))
    vmes=vfecha[3:5]
    mes=int(vmes)
    cantit[mes]+=1
    cantip[mes]+=1
    acut[mes]=acut[mes]+vtemp
    acup[mes]=acup[mes]+vpre
    votro=input('¿Desea continuar?:')
for e in range(1,13):
    vpromt[e]=acut[e]/cantit[e]
emax=1
emin=1
for e in range(1,13):
    if vpromt[e]>vpromt[emax]:
        emax=e
for e in range(1,13):
    if vpromt[e]<vpromt[emin]:
        emin=e
print('Mes con mayor temperatura:',emax)
print('Mes con menor temperatura:',emin)
for i in range(1,13):
    vpromp[i]=acup[i]/cantip[i]
imax=1
imin=1
for i in range(1,13):
    if vpromp[i]>vpromp[imax]:
        imax=i
for i in range(1,13):
    if vpromp[i]<vpromp[imin]:
        imin=i
print('Mes con mayor presion:',imax)
print('Mes con menor presion:',imin)
    
    