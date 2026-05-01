x=0
acuh=0
vmayor=0
varchisocios=open('socios.txt','r')
vdepo=input('Ingrese letra del deporte[b,f,v]:')
vregistro=varchisocios.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    if vector[4]==vdepo:
        x+=1
        valtu=float(vector[2])
        vedad=int(vector[3])
        acuh=acuh+valtu
        if vedad>vmayor:
            vmayor=vedad
    vregistro=varchisocios.readline().rstrip()
vproh=acuh/x
print(x)
print(vproh)
print(vmayor)
varchisocios.close()