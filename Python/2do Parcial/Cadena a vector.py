elementos=5
v=['']*elementos
vregistro=input('Ingrese apellidos:')
vlargo=len(vregistro)
x=0
e=0
while x<vlargo:
    if vregistro[x]==';':
        e=e+1
    else:
        v[e]=v[e]+vregistro[x]
    x+=1
for e in range(0,elementos):
    print(v[e])
        