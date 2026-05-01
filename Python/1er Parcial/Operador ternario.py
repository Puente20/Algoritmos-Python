#De esta forma
vnro=int(input('Ingresa número entero:'))
vauxi=vnro%2
if vauxi==0:
    print('Par')
else:
    print('Impar')
#A esta
print('Par'if vauxi==0 else 'Impar')