elementos=10
v=[0]*elementos
import random
def fordenar(pv):
    ef=0
    for barrido in range(1,elementos):
        for ev in range(ef+1,elementos):
            if v[ef]>v[ev]:
                vauxi=v[ef]
                v[ef]=v[ev]
                v[ev]=vauxi
        ef+=1
    return pv
#Prg ppal
z=0
for c in range(0,elementos):
    v[c]=random.randint(5,15)
v=fordenar(v)
vcontrol=v[0]
for x in range(0,elementos):
    if v[x]==vcontrol:
        z+=1
    else:
        print('Número:',vcontrol)
        print('Cantidad de repeticiones:',z)
        vcontrol=v[x]
        z=1
print('Número:',vcontrol)
print('Cantidad de repeticiones:',z)

    


    