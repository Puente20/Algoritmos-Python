velem=5
vector=['']*velem
import shutil
shutil.copy('socios.txt','sociosbkp.txt') #Copio el archivo por las dudas
varchisocios=open('socios.txt','r')
varchinew=open('sociosnew.txt','w')
vnrosocioborrar=int(input('Número de socio a borrar:'))
vregistro=varchisocios.readline().rstrip() #No hace falta porque no trabajamos con el deporte
while vregistro!='':
    vector=vregistro.split(';')
    vnrosocio=int(vector[0])
    if vnrosocio!=vnrosocioborrar:
        varchinew.write(vregistro)
        varchinew.write('\n')
    vregistro=varchisocios.readline().rstrip()
varchisocios.close()
varchinew.close()
shutil.copy('sociosnew.txt','socios.txt')
