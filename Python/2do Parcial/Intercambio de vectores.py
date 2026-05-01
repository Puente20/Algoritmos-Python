elementos=10
v=[0]*elementos
import random
for c in range(0,elementos):
    v[c]=random.randint(1,10)
print('Vector original:',v)
n=len(v)
for c in range(0,elementos//2):
    vauxi=v[c]
    v[c]=v[n-c-1] #El 1 va porque en python el vector arranca de 0
    v[n-c-1]=vauxi
print('Vector intercambiado:',v)


    