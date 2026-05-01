elementos=100
v=[0]*elementos
import random
for e in range(0,elementos):
    vnros=random.randint(1,100)
    v[e]=vnros
ef=0
for barrido in range(1,elementos):
    for ev in range(ef+1,elementos):
        if v[ef]>v[ev]:
            vauxi=v[ef]
            v[ef]=v[ev]
            v[ev]=vauxi
    ef+=1
for e in range(90,100):
    print(v[e])