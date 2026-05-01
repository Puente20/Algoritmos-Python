elementos=4
v=['']*elementos
for e in range(0,elementos):
    vapellido=input('Ingrese apellido:')
    v[e]=vapellido
vregistro=''
x=0
while x<4:
    vregistro=vregistro+v[x]
    if x<3:
        vregistro=vregistro+';'
    x+=1
print(vregistro)