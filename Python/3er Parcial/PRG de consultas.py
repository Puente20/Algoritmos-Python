vseñal=0
varchisocios=open('socios.txt','r')
vnrosociobuscar=int(input('Ingrese número de socio que desea buscar:'))
vregistro=varchisocios.readline().rstrip()
while vseñal==0 and vregistro!='':
    vector=vregistro.split(';')
    vnrosocio=int(vector[0])
    if vnrosociobuscar==vnrosocio:
        print(vector[0])
        print(vector[1])
        print(vector[2])
        print(vector[3])
        print(vector[4])
        vseñal=1
    vregistro=varchisocios.readline().rstrip()
if vseñal==0:
    print('Inexistente')
varchisocios.close()