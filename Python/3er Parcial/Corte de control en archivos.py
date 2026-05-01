def fseparar(pregistro):
    vector=pregistro.split(';')
    cnrohorno=int(vector[0])
    ctp=float(vector[1])
    ct=vector[0]
    return cnrohorno,ctp,ct
#PRG PPAL
varchiprodu=open('Produ.txt','r')
z=0
acutp=0
vregistro=varchiprodu.readline().rstrip()
while vregistro!='':
    cnrohorno,ctp,ct=fseparar(vregistro)
    vcontrolnh=cnrohorno
    z=0
    acutp=0
    while vregistro!='' and vcontrolnh==cnrohorno:
        z+=1
        acutp=acutp+ctp
        vregistro=varchiprodu.readline().rstrip()
        if vregistro !='':
            cnrohorno,ctp,ct=fseparar(vregistro)
    print(vcontrolnh,z,acutp)
varchiprodu.close()