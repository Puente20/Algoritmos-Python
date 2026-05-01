x=0
varchisocio=open('socios.txt','r')
vdepo=input('Ingrese la letra del deporte[b,v,f]:')
vregistro=varchisocio.readline().rstrip()
while vregistro!='':
    vector=vregistro.split(';')
    if vdepo==vector[4]:
        x+=1
        print(vector[0])
        print(vector[1])
        print(vector[2])
        print(vector[3])
        print(vector[4])
    vregistro=varchisocio.readline().rstrip()
print('Cantidad de socios que practican',vdepo,':',x)
varchisocio.close()
    
