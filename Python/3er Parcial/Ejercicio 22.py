cv=[0]*51
tp=[0]*51
tps=[0]*3
varchi=open('viajes_micros.txt','r')
vregistro=varchi.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vnromicro=int(vector[2])
    vpasa=int(vector[1])
    cv[vnromicro]+=1
    tp[vnromicro]=tp[vnromicro]+vpasa
    vfecha=vector[0]
    vectorf=vfecha.split('/')
    vmes=int(vectorf[1])
    match vmes:
        case 1|2|3|4|5|6:
            vsemestre=1
        case 7|8|9|10|11|12:
            vsemestre=2
    tps[vsemestre]=tps[vsemestre]+vpasa
    vregistro=varchi.readline().rstrip()
for x in range(1,51):
    print('El micro',x,'realizó',cv[x],'viaje/viajes')
    print('El micro',x,'transportó',tp[x],'pasajero/pasajeros')
for c in range(1,3):
    print('En el semestre',c,'se transportaron',tps[c],'pasajeros')
varchi.close()
                