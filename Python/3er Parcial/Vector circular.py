velementos=3
v=['']*velementos
votro=''
vnuevoelemento=-1
while votro!='N':
    vdato=input('Apellido:')
    vnuevoelemento=(vnuevoelemento+1)%velementos
    v[vnuevoelemento]=vdato
    votro=input('¿Desea continuar?[S/N]:')
for c in range(0,velementos):
    print(v[c])