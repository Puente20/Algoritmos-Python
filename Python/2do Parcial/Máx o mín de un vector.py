import random
emaxi=0
v=[0]*5
for c in range(0,5):
    v[c]=random.randint(1,100)
for e in range(0,5):
    if v[e]>v[emaxi]:
        emaxi=e
print('Vector:',v)
print('Máximo',v[emaxi])