def fnrofilamayor(pmatriz):
    vmaxi=0
    for f in range(0,5):
        acu=0
        for c in range(0,5):
            acu=acu+pmatriz[f][c]
        if acu>vmaxi:
            vmaxi=acu
            vauxif=f
    return vauxif
#PRG PPAL
import random
matriz=[[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
for c in range(0,5):
    for f in range(0,5):
        vdato=random.randint(1,10)
        matriz[f][c]=vdato
print(matriz)
print(fnrofilamayor(matriz))