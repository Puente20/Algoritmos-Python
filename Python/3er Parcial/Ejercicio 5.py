def fbinaria(vector_legajo,lega_buscar):
    vprimero=0
    vultimo=999
    vsenial=0
    while vsenial==0 and vector_legajo[vprimero]<=lega_buscar and vector_legajo[vultimo]>=lega_buscar:
        vcentral=(vprimero+vultimo)//2
        if vector_legajo[vcentral]==lega_buscar:
            vnroele=vcentral
            vsenial=1
        else:
            if vector_legajo[vcentral]<lega_buscar:
                vprimero=vcentral+1
            else:
                vultimo=vcentral-1
    if vsenial==0:
        vnroele=-1
    return vnroele
#PRG PPAL
import random
v=[0]*1000
for c in range(0,1000):
    v[c]=random.randint(1,10000)
v.sort()
vector=v
print(vector)
vlegajo=int(input('Ingrese número de legajo a buscar:'))
vnro=fbinaria(v,vlegajo)
if vnro==-1:
    print('Legajo inexistente')
else:
    print('Legajo existente')
    print(vnro)
    