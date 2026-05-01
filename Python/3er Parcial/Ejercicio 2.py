cp=[0]*31
tph=[0.0]*31
tpc=[0.0]*4
varchiprodu=open('produ_cobre.txt','r')
vregistro=varchiprodu.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vtone=float(vector[2])
    vnroh=int(vector[3])
    cp[vnroh]+=1
    tph[vnroh]=tph[vnroh]+vtone
    vfecha=vector[0]
    vectorf=vfecha.split('/')
    vmes=int(vectorf[0])
    match vmes:
        case 1|2|3|4:
            vcuatri=1
        case 5|6|7|8:
            vcuatri=2
        case 9|10|11|12:
            vcuatri=3
    tpc[vcuatri]=tpc[vcuatri]+vtone
    vregistro=varchiprodu.readline().rstrip()
for x in range(1,31):
    print('El horno',x,'realizó',cp[x],'producción/producciones')
    print('El horno',x,'produjo',tph[x],'toneladas')
for c in range(1,4):
    print('En el cuatrimestre',c,'se produjeron',tpc[c],'toneladas')
varchiprodu.close()
    
    