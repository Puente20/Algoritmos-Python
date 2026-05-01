velem=11
cp=[0]*velem
ttp=[0.0]*velem
varchiprodu=open('produc.txt','r')
vregistro=varchiprodu.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    vnrohorno=int(vector[1])
    vtp=float(vector[2])
    cp[vnrohorno]=cp[vnrohorno]+1
    ttp[vnrohorno]=ttp[vnrohorno]+vtp
    vregistro=varchiprodu.readline().rstrip()
for x in range(1,velem):
    print(x,cp[x],ttp[x])
varchiprodu.close()
