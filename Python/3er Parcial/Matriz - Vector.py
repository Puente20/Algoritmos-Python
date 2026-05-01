m=[[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
import random
def fmatriztotal(pmatriz):
    va=[0]*4
    for f in range(0,4):
        acum=0
        for c in range(0,3):
            acum=acum+pmatriz[f][c]
        va[f]=acum
    vmaxi=-1000000
    for e in range(0,4):
        if va[e]>vmaxi:
            vmaxi=va[e]
    for e in range(0,4):
        if va[e]==vmaxi:
            print('Mayor fila:',e)
    return
#PRG PPAL
for c in range(0,3):
    for f in range(0,4):
        m[f][c]=random.randint(100,200)
fmatriztotal(m)
