vbase=vexp=vpote=c=0
vbase=int(input('Base:'))
vexpo=int(input('Exponente:'))
vpote=1
for c in range(1,vexpo+1):
    vpote=vbase*vpote
print('Potencia:',vpote)
    