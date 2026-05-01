elementos=7
v=[0]*elementos
import random
for c in range(0,elementos):
    v[c]=random.randint(1,100)
ef=0
for barrido in range(1,elementos):
    for ev in range(ef+1,elementos):
        if v[ef]>v[ev]:
            vauxi=v[ef]
            v[ef]=v[ev]
            v[ev]=vauxi
    ef+=1
for c in range(0,elementos):
    print(v[c])
