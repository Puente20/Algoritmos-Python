cv=[0]*41
aimp=[0.0]*41
aimpm=[0.0]*13
emaxi=0
varchi=open('ventas.txt','r')
vregistro=varchi.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vnrov=int(vector[0])
    vfecha=vector[1]
    vimp=float(vector[2])
    cv[vnrov]+=1
    aimp[vnrov]=aimp[vnrov]+vimp
    vectorf=vfecha.split('/')
    vmes=int(vectorf[1])
    aimpm[vmes]=aimpm[vmes]+vimp
    vregistro=varchi.readline().rstrip()
for x in range(1,41):
    print('El vendedor',x,'realizó',cv[x],'venta/ventas')
    print('El vendedor',x,'facturó',aimp[x])
for c in range(1,13):
    print('En el mes',c,'se facturó:',aimpm[c])
for e in range(1,41):
    if cv[e]>cv[emaxi]:
        emaxi=e
for e in range(1,41):
    if cv[e]==cv[emaxi]:
        print('Número de vendedor con la mayor cantidad de ventas:',e)
varchi.close()
