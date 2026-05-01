import math
va=float(input('Ingrese valor de a:'))
vb=float(input('Ingrese valor de b:'))
vc=float(input('Ingrese valor de c:'))
vx1=(-vb+math.sqrt(vb**2-4*va*vc))/2*va
vx2=(-vb-math.sqrt(vb**2-4*va*vc))/2*va
print('Raíz 1:',vx1)
print('Raíz 2:',vx2)