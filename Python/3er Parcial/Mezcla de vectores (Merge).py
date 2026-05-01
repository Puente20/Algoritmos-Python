import random
v1=[0]*5
v2=[0]*5
m=[0]*10
for c in range(0,5):
    v1[c]=random.randint(0,100)
v1.sort()
print(v1)
for c in range(0,5):
    v2[c]=random.randint(0,100)
v2.sort()
print(v2)
x1=0
x2=0
z=0
while x1<5 and x2<5:
    if v1[x1]<v2[x2]:
        m[z]=v1[x1]
        x1+=1
    else:
        m[z]=v2[x2]
        x2+=1
    z+=1
if x1==5:
    for e in range(x2,5):
        m[z]=v2[e]
        z+=1
else:
    for e in range(x1,5):
        m[z]=v1[e]
        z+=1
for z in range(0,10):
    print(m[z])
    
    
    
        
        
