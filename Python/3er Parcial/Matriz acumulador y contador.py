mc=[[0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0]]
ma=[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]]
va=[0.0]*5
for f in range(0,5):
    for c in range(0,11):
        mc[f][c]=0
        ma[f][c]=0
votro=''
while votro!='N':
    vnros=int(input('Ingrese número de sucursal:'))
    vfecha=input('Ingrese fecha(dd/mm/aaaa):')
    vtp=float(input('Ingese toneladas producidas:'))
    vnroh=int(input('Ingrese número de horno:'))
    mc[vnros][vnroh]=mc[vnros][vnroh]+1
    ma[vnros][vnroh]=ma[vnros][vnroh]+vtp
    votro=input('¿Desea continuar?:')
for f in range(1,5):
    acum=0
    for c in range(1,11):
        acum=acum+ma[f][c]
    va[f]=acum
emax=0
for e in range(1,5):
    if va[e]>va[emax]:
        emax=e
for e in range(1,5):
    if va[e]==va[emax]:
        print('Número de sucursal con mayor toneladas producidas:',e)
print('Producciones por cada horno, por cada número de sucursal',mc)
print('Total de toneladas producidas por cada horno, por cada número de sucursal:',ma)
print('Tonaladas por cada sucursal:',va)