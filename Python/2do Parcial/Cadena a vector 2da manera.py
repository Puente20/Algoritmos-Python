elementos=4
v=[0]*elementos
vregistro=''
for e in range (0,elementos):
    vapel=input('Ingrese apellido:')
    vregistro=vregistro+vapel
    if e<3:
        vregistro=vregistro+';'
print(vregistro)
x=0
y=0
vpri=0
vlargo=len(vregistro)
while y<vlargo:
    if vregistro[y]==';':
        v[x]=vregistro[vpri:y]
        x+=1
        vpri=y+1
    y+=1
v[x]=vregistro[vpri:] #Hasta el final incluído
for e in range(0,elementos):
    print(v[e])
