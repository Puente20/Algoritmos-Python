vmayor=-100000
c=0
while c<5:
    c+=1
    vnrosocio=int(input('Ingrese número de socio:'))
    vapel=input('Ingrese apellido:')
    vcate=input('Ingrese categoria:')
    if vnrosocio>vmayor:
        vmayor=vnrosocio
        vauxiapel=vapel
        vauxicate=vcate
print('El mayor número de socio es:',vmayor)
print('Apellido de la persona con mayor número de socio:',vauxiapel)
print('Categoría de la persona con mayor número de socio:',vauxicate)