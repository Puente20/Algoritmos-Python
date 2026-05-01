def fmatriztotal(pmatriz):
    emaxi=0
    va=[0]*4
    for f in range(0,4):
        acum=0
        for c in range(0,3):
            acum=acum+pmatriz[f][c]
        va[f]=acum
    for e in range(0,4):
        if va[e]>va[emaxi]:
            emaxi=e
    for e in range(0,4):
        if va[e]==va[emaxi]:
            print(e)
    return
#PRG PPAL
m=[[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
import random
for c in range(0,3):
    for f in range(0,4):
        m[f][c]=random.randint(0,5)
print(m)
fmatriztotal(m)